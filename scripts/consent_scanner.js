#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";

const TRACKER_RULES = [
  { name: "Google Analytics / GTM", pattern: /(googletagmanager\.com|google-analytics\.com|\bgtag\s*\()/i },
  { name: "Meta / Facebook Pixel", pattern: /(connect\.facebook\.net|\bfbq\s*\()/i },
  { name: "TikTok Pixel", pattern: /(analytics\.tiktok\.com|\bttq\s*\.)/i },
  { name: "Hotjar", pattern: /(static\.hotjar\.com|\bhj\s*\()/i },
  { name: "Mixpanel", pattern: /(cdn\.mxpnl\.com|\bmixpanel\.)/i },
  { name: "Segment", pattern: /(cdn\.segment\.com|analytics\.load\s*\()/i },
];

function printHelp() {
  console.log([
    "Vietnam PDPD Consent & Cookie Scanner (Decree 13/2023/ND-CP)",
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
  const trackers = TRACKER_RULES.filter((r) => r.pattern.test(content)).map((r) => r.name);
  const preTickedMatches = content.match(/<input[^>]*type=["']checkbox["'][^>]*\bchecked\b/gi) ?? [];
  const hasBanner = /(cookie[-_]?banner|cookie[-_]?consent|thong bao.*cookie)/i.test(content);
  const hasReject = /(reject|tu choi|decline)/i.test(content);
  const hasWithdraw = /(withdraw|rut lai su dong y)/i.test(content);

  const issues = [];
  if (preTickedMatches.length > 0) {
    issues.push("Pre-ticked consent checkbox detected (violates Article 11.2 Decree 13/2023/ND-CP).");
  }
  if (trackers.length > 0 && !hasBanner) {
    issues.push(`Trackers detected (${trackers.join(", ")}) without a cookie consent banner.`);
  }
  if (hasBanner && !hasReject) {
    issues.push("Cookie banner lacks a visible reject/decline non-essential option.");
  }
  if (hasBanner && !hasWithdraw) {
    issues.push("No consent withdrawal link detected near cookie banner.");
  }

  return {
    file: filePath,
    has_cookie_banner: hasBanner,
    has_reject_control: hasReject,
    has_withdraw_link: hasWithdraw,
    pre_ticked_checkboxes: preTickedMatches.length,
    detected_trackers: trackers,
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
    scanned_files: results.length,
    action_required_files: results.filter((r) => r.status === "ACTION_REQUIRED").length,
    results,
  };

  const rendered = asJson
    ? JSON.stringify(summary, null, 2)
    : results
        .map((r) => `[${r.status}] ${r.file} | banner=${r.has_cookie_banner} reject=${r.has_reject_control} withdraw=${r.has_withdraw_link} trackers=${r.detected_trackers.length} issues=${r.issues.length}`)
        .join("\n");

  if (outputPath) {
    fs.writeFileSync(outputPath, rendered + "\n", "utf-8");
  } else {
    console.log(rendered);
  }
  return 0;
}

process.exitCode = main();
