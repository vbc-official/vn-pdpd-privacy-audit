#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";

const TRACKER_RULES = [
  { name: "GA4 / Google Analytics / GTM", sensitive: true, pattern: /(googletagmanager\.com|google-analytics\.com|\bgtag\s*\()/i },
  { name: "Meta Pixel", sensitive: true, pattern: /(connect\.facebook\.net|\bfbq\s*\()/i },
  { name: "TikTok Pixel", sensitive: true, pattern: /(analytics\.tiktok\.com|\bttq\s*\.)/i },
  { name: "Hotjar", sensitive: true, pattern: /(static\.hotjar\.com|\bhj\s*\()/i },
  { name: "Mixpanel", sensitive: true, pattern: /(cdn\.mxpnl\.com|\bmixpanel\.)/i },
  { name: "Segment", sensitive: true, pattern: /(cdn\.segment\.com|analytics\.load\s*\()/i },
];

function normalizeText(text) {
  return text
    .replace(/đ/g, "d")
    .replace(/Đ/g, "D")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
}

function hasActiveNd13Citation(content) {
  const norm = normalizeText(content.replace(/<[^>]+>/g, " "));
  const regex = /13\/2023(?:\/nd-cp)?/g;
  let match;
  while ((match = regex.exec(norm)) !== null) {
    const start = Math.max(0, match.index - 35);
    const prefix = norm.slice(start, match.index);
    if (prefix.includes("thay the") || prefix.includes("het hieu luc")) {
      continue;
    }
    return true;
  }
  return false;
}

function printHelp() {
  console.log([
    "Vietnam PDPD Consent & Cookie Scanner (Luat 91/2025/QH15 & ND 356/2025/ND-CP)",
    "",
    "Usage:",
    "  node scripts/consent_scanner.js <file-or-dir> [--json] [--output <path>]",
  ].join("\n"));
}

function collectFiles(targetPath) {
  const stat = fs.statSync(targetPath);
  if (stat.isFile()) {
    return [targetPath];
  }
  const results = [];
  for (const entry of fs.readdirSync(targetPath, { withFileTypes: true })) {
    const full = path.join(targetPath, entry.name);
    if (entry.isDirectory()) {
      if (entry.name === "node_modules" || entry.name === ".git") continue;
      results.push(...collectFiles(full));
    } else if (/\.(html?|jsx?|tsx?)$/i.test(entry.name)) {
      results.push(full);
    }
  }
  return results;
}

function scanFile(filePath) {
  const content = fs.readFileSync(filePath, "utf-8");
  const norm = normalizeText(content);
  const matchedTrackers = TRACKER_RULES.filter((r) => r.pattern.test(content));
  const trackers = matchedTrackers.map((r) => r.name);
  const sensitiveTrackers = matchedTrackers.filter((r) => r.sensitive).map((r) => r.name);
  const preTickedMatches = content.match(/<input[^>]*type=["']checkbox["'][^>]*\bchecked\b/gi) ?? [];
  const hasBanner = /(cookie[-_]?banner|cookie[-_]?consent|thong bao.*cookie)/i.test(norm);
  const hasReject = /(reject|tu choi|decline)/i.test(norm);
  const hasWithdraw = /(withdraw|rut lai su dong y)/i.test(norm);
  const outdatedLaw = hasActiveNd13Citation(content);

  const issues = [];
  const warnings = [];

  if (outdatedLaw) {
    issues.push("OUTDATED_LAW: Tài liệu HTML vẫn viện dẫn Nghị định 13/2023/NĐ-CP đã hết hiệu lực. Cần cập nhật sang Luật 91/2025/QH15 & Nghị định 356/2025/NĐ-CP.");
  }
  if (preTickedMatches.length > 0) {
    issues.push("Phát hiện ô checkbox tích chọn sẵn (vi phạm nguyên tắc đồng ý của Luật 91/2025/QH15).");
  }
  if (sensitiveTrackers.length > 0) {
    warnings.push(`Trình theo dõi hành vi (${sensitiveTrackers.join(", ")}) được phân loại là Dữ liệu cá nhân nhạy cảm theo Nghị định 356/2025/NĐ-CP.`);
    if (!hasBanner) {
      issues.push(`Phát hiện trình theo dõi hành vi nhạy cảm (${sensitiveTrackers.join(", ")}) nhưng thiếu banner xin đồng ý cookie.`);
    }
  }
  if (hasBanner && !hasReject) {
    issues.push("Banner cookie thiếu nút từ chối cookie không thiết yếu ngang hàng với nút đồng ý.");
  }
  if (hasBanner && !hasWithdraw) {
    issues.push("Thiếu liên kết rút lại sự đồng ý gần banner cookie.");
  }

  return {
    file: filePath,
    legal_framework: "Luật 91/2025/QH15 & Nghị định 356/2025/NĐ-CP",
    outdated_law_detected: outdatedLaw,
    has_cookie_banner: hasBanner,
    has_reject_control: hasReject,
    has_withdraw_link: hasWithdraw,
    pre_ticked_checkboxes: preTickedMatches.length,
    detected_trackers: trackers,
    sensitive_behavioral_trackers: sensitiveTrackers,
    warnings,
    issues,
    status: issues.length === 0 ? "PASS" : "ACTION_REQUIRED",
  };
}

function main() {
  const argv = process.argv.slice(2);
  if (argv.length === 0 || argv.includes("--help") || argv.includes("-h")) {
    printHelp();
    return 0;
  }

  const target = argv.find((a) => !a.startsWith("-"));
  const asJson = argv.includes("--json");
  const outIdx = argv.indexOf("--output");
  const outputPath = outIdx !== -1 ? argv[outIdx + 1] : undefined;

  if (!target || !fs.existsSync(target)) {
    console.error(`Error: Target not found: ${target ?? "(none)"}`);
    return 2;
  }

  const files = collectFiles(target);
  const results = files.map(scanFile);
  const summary = {
    tool: "vn-pdpd-consent-scanner",
    version: "2.0.0",
    legal_framework: "Luật 91/2025/QH15 & Nghị định 356/2025/NĐ-CP",
    scanned_files: results.length,
    action_required_files: results.filter((r) => r.status === "ACTION_REQUIRED").length,
    results,
  };

  const rendered = asJson
    ? JSON.stringify(summary, null, 2)
    : results
        .map((r) => `[${r.status}] ${r.file} | outdated_law=${r.outdated_law_detected} banner=${r.has_cookie_banner} reject=${r.has_reject_control} withdraw=${r.has_withdraw_link} sensitive_trackers=${r.sensitive_behavioral_trackers.length} issues=${r.issues.length}`)
        .join("\n");

  if (outputPath) {
    fs.writeFileSync(outputPath, rendered + "\n", "utf-8");
  } else {
    console.log(rendered);
  }
  return 0;
}

process.exitCode = main();
