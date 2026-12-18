#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

interface OrganizationInfo {
  name?: string;
  tax_id?: string;
  address?: string;
  website?: string;
  dpo_name?: string;
  dpo_email?: string;
  dpo_phone?: string;
  is_sme_or_startup?: boolean;
}

interface ThirdPartyInfo {
  name?: string;
  role?: string;
  country?: string;
  dpa_signed?: boolean;
}

interface CrossBorderInfo {
  enabled?: boolean;
  destination_countries?: string[];
  safeguards?: string[];
  a05_filing_prepared?: boolean;
}

interface AppConfig {
  organization?: OrganizationInfo;
  application?: {
    name?: string;
    type?: string;
    is_sme_or_startup?: boolean;
    is_data_processing_service?: boolean;
    processes_sensitive_data?: boolean;
    processes_children_data?: boolean;
    estimated_subjects?: number;
  };
  data_categories?: {
    basic?: string[];
    sensitive?: string[];
  };
  processing?: {
    purposes?: string[];
    methods?: string[];
    retention_months?: number;
    response_sla_working_days?: number;
    deletion_completion_sla_days?: number;
    update_cycle_months?: number;
    major_change_notify_days?: number;
  };
  third_parties?: ThirdPartyInfo[];
  cross_border_transfer?: CrossBorderInfo;
}

interface DpiaChecklistItem {
  id: string;
  article: string;
  requirement: string;
  status: "READY" | "ACTION_REQUIRED" | "EXEMPT_5_YEARS";
  details: string;
}

interface Article41Evaluation {
  eligible: boolean;
  reason: string;
  disqualifiers: string[];
}

const currentFile = fileURLToPath(import.meta.url);
const scriptDir = path.dirname(currentFile);

function printHelp(): void {
  const helpText = [
    "Vietnam PDPD DPIA & Cross-Border Transfer Generator (Luat 91/2025/QH15 & ND 356/2025/ND-CP)",
    "",
    "Usage:",
    "  node scripts/dpia_generator.ts [options]",
    "",
    "Options:",
    "  --input <path>    Path to app config JSON (defaults to templates/sample-app-config.json)",
    "  --format <fmt>    Output format: md | json (default: md)",
    "  --output <path>   Optional output file path",
    "  --help            Show this help message",
  ].join("\n");
  console.log(helpText);
}

function parseArgs(argv: string[]): { input: string; format: "md" | "json"; output?: string; help: boolean } {
  const defaultInput = path.resolve(scriptDir, "..", "templates", "sample-app-config.json");
  let input = defaultInput;
  let format: "md" | "json" = "md";
  let output: string | undefined;
  let help = false;

  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === "--help" || arg === "-h") {
      help = true;
    } else if (arg === "--input" && argv[i + 1]) {
      input = argv[i + 1];
      i += 1;
    } else if (arg === "--format" && (argv[i + 1] === "json" || argv[i + 1] === "md")) {
      format = argv[i + 1] as "md" | "json";
      i += 1;
    } else if (arg === "--output" && argv[i + 1]) {
      output = argv[i + 1];
      i += 1;
    }
  }
  return { input, format, output, help };
}

function evaluateArticle41(config: AppConfig): Article41Evaluation {
  const app = config.application ?? {};
  const org = config.organization ?? {};
  const isSmeOrStartup = Boolean(app.is_sme_or_startup ?? org.is_sme_or_startup ?? false);
  const isProcessingService = Boolean(app.is_data_processing_service ?? false);
  const processesSensitive = Boolean(app.processes_sensitive_data ?? false);
  const estimatedSubjects = app.estimated_subjects ?? 0;

  const disqualifiers: string[] = [];
  if (isProcessingService) {
    disqualifiers.push("Kinh doanh dịch vụ xử lý dữ liệu cá nhân");
  }
  if (processesSensitive) {
    disqualifiers.push("Có xử lý dữ liệu cá nhân nhạy cảm");
  }
  if (estimatedSubjects >= 100000) {
    disqualifiers.push(`Quy mô >= 100.000 chủ thể dữ liệu (${estimatedSubjects})`);
  }

  const eligible = isSmeOrStartup && disqualifiers.length === 0;
  if (!isSmeOrStartup) {
    return {
      eligible: false,
      disqualifiers,
      reason: "Không thuộc nhóm SME/Startup/Siêu nhỏ/HKD (is_sme_or_startup=false) - Bắt buộc lập DPIA.",
    };
  }
  if (eligible) {
    return {
      eligible: true,
      disqualifiers,
      reason: "Đủ điều kiện miễn trừ 5 năm theo Điều 41 NĐ 356/2025/NĐ-CP.",
    };
  }
  return {
    eligible: false,
    disqualifiers,
    reason: `Không được miễn trừ theo Điều 41 NĐ 356/2025/NĐ-CP do: ${disqualifiers.join("; ")}.`,
  };
}

function buildDpiaChecklist(config: AppConfig, exemption: Article41Evaluation): DpiaChecklistItem[] {
  const org = config.organization ?? {};
  const proc = config.processing ?? {};
  const xb = config.cross_border_transfer ?? {};
  const thirdParties = config.third_parties ?? [];

  const respSla = proc.response_sla_working_days;
  const delSla = proc.deletion_completion_sla_days;
  const dualSlaOk =
    typeof respSla === "number" &&
    respSla <= 2 &&
    typeof delSla === "number" &&
    delSla <= 20;

  const items: DpiaChecklistItem[] = [
    {
      id: "DPIA-00",
      article: "Điều 41 NĐ 356/2025/NĐ-CP",
      requirement: "Xét miễn trừ 5 năm cho SME/Startup/Siêu nhỏ/HKD",
      status: exemption.eligible ? "EXEMPT_5_YEARS" : "READY",
      details: exemption.reason,
    },
    {
      id: "DPIA-01",
      article: "Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP",
      requirement: "Thông tin Bên kiểm soát & Nhân sự/Bộ phận DPO",
      status: org.name && org.tax_id && (exemption.eligible || org.dpo_email) ? "READY" : "ACTION_REQUIRED",
      details: `${org.name ?? "Thiếu"} (MST: ${org.tax_id ?? "Thiếu"}) - DPO: ${org.dpo_name ?? "Thiếu"} (${org.dpo_email ?? "Thiếu"})`,
    },
    {
      id: "DPIA-02",
      article: "Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP",
      requirement: "Mục đích xử lý & Phân loại dữ liệu (Cơ bản / Nhạy cảm mới)",
      status: (proc.purposes?.length ?? 0) > 0 && (config.data_categories?.basic?.length ?? 0) > 0 ? "READY" : "ACTION_REQUIRED",
      details: `Mục đích: ${proc.purposes?.length ?? 0}; Cơ bản: ${config.data_categories?.basic?.length ?? 0}; Nhạy cảm: ${config.data_categories?.sensitive?.length ?? 0}`,
    },
    {
      id: "DPIA-03",
      article: "Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP",
      requirement: "Biện pháp bảo vệ kỹ thuật & tổ chức",
      status: (proc.methods?.length ?? 0) > 0 ? "READY" : "ACTION_REQUIRED",
      details: (proc.methods ?? []).join("; ") || "Chưa mô tả biện pháp bảo mật",
    },
    {
      id: "DPIA-04",
      article: "Nghị định 356/2025/NĐ-CP (SLA kép)",
      requirement: "Lưu trữ & SLA kép (Phản hồi <= 02 ngày làm việc, Xóa toàn bộ <= 20 ngày, cấm khôi phục)",
      status: typeof proc.retention_months === "number" && dualSlaOk ? "READY" : "ACTION_REQUIRED",
      details: `Lưu trữ: ${proc.retention_months ?? "N/A"} tháng; Phản hồi: ${respSla ?? "N/A"} ngày làm việc; Xóa toàn bộ: ${delSla ?? "N/A"} ngày`,
    },
    {
      id: "DPIA-05",
      article: "Nghị định 356/2025/NĐ-CP",
      requirement: "Nộp 01 bản gốc DPIA cho Cục A05 trong 60 ngày & Cập nhật định kỳ",
      status: "READY",
      details: `Nộp 01 bản gốc trong 60 ngày; A05 phản hồi trong 11 ngày làm việc; cập nhật định kỳ ${proc.update_cycle_months ?? 6} tháng (nếu thay đổi) hoặc ${proc.major_change_notify_days ?? 10} ngày khi có thay đổi lớn.`,
    },
  ];

  if (xb.enabled) {
    const allDpaSigned = thirdParties.every((tp) => tp.dpa_signed === true);
    items.push({
      id: "XB-01",
      article: "Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP",
      requirement: "Hồ sơ Đánh giá tác động chuyển dữ liệu ra nước ngoài (Cục A05)",
      status: xb.a05_filing_prepared && allDpaSigned && (xb.destination_countries?.length ?? 0) > 0 ? "READY" : "ACTION_REQUIRED",
      details: `Quốc gia đích: ${(xb.destination_countries ?? []).join(", ") || "Chưa có"}; Ký DPA: ${allDpaSigned}; Hồ sơ A05: ${Boolean(xb.a05_filing_prepared)}`,
    });
  }

  return items;
}

function renderMarkdown(config: AppConfig, exemption: Article41Evaluation, items: DpiaChecklistItem[]): string {
  const org = config.organization ?? {};
  const lines = [
    "# HỒ SƠ ĐÁNH GIÁ TÁC ĐỘNG XỬ LÝ DỮ LIỆU CÁ NHÂN (DPIA)",
    "",
    `- **Căn cứ pháp lý**: Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 & Nghị định số 356/2025/NĐ-CP`,
    `- **Tổ chức**: ${org.name ?? "N/A"} (MST: ${org.tax_id ?? "N/A"})`,
    `- **Website**: ${org.website ?? "N/A"}`,
    `- **DPO**: ${org.dpo_name ?? "N/A"} (${org.dpo_email ?? "N/A"})`,
    `- **Ứng dụng**: ${config.application?.name ?? "N/A"} (${config.application?.estimated_subjects ?? "N/A"} chủ thể dữ liệu)`,
    `- **Miễn trừ Điều 41 NĐ 356/2025**: ${exemption.eligible ? "Đủ điều kiện miễn trừ 5 năm" : "Không miễn trừ"} - ${exemption.reason}`,
    "",
    "## Danh mục kiểm tra tuân thủ",
    "",
    "| ID | Điều khoản | Yêu cầu | Trạng thái | Chi tiết |",
    "| --- | --- | --- | --- | --- |",
  ];

  for (const item of items) {
    lines.push(`| ${item.id} | ${item.article} | ${item.requirement} | **${item.status}** | ${item.details} |`);
  }

  lines.push("");
  lines.push("## Lưu ý pháp lý (Cục A05, Nghị định 30/2020/NĐ-CP & Chế tài xử phạt)");
  lines.push("- Nộp **01 bản gốc** Hồ sơ DPIA và Hồ sơ chuyển dữ liệu ra nước ngoài cho **Cục A05 (Bộ Công an)** trong vòng **60 ngày** kể từ ngày bắt đầu xử lý/chuyển dữ liệu.");
  lines.push("- Thời hạn Cục A05 thẩm định và phản hồi hồ sơ: **11 ngày làm việc**.");
  lines.push("- Cập nhật hồ sơ định kỳ mỗi **6 tháng** (nếu có thay đổi) hoặc thông báo trong vòng **10 ngày** khi có thay đổi lớn.");
  lines.push("- **Cảnh báo xử phạt**: Mức phạt hành chính tối đa lên đến **5% doanh thu năm trước liền kề tại Việt Nam** hoặc **3 tỷ đồng** (3.000.000.000 VNĐ) đối với vi phạm nghiêm trọng.");

  return lines.join("\n") + "\n";
}

function main(): number {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    printHelp();
    return 0;
  }

  if (!fs.existsSync(args.input)) {
    console.error(`Error: Input file not found: ${args.input}`);
    return 2;
  }

  const raw = fs.readFileSync(args.input, "utf-8");
  const config = JSON.parse(raw) as AppConfig;
  const exemption = evaluateArticle41(config);
  const checklist = buildDpiaChecklist(config, exemption);

  const outputText = args.format === "json"
    ? JSON.stringify({
        legal_framework: "Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Nghị định 356/2025/NĐ-CP",
        organization: config.organization?.name ?? "Unknown",
        article_41_exemption: exemption,
        a05_filing_sla: {
          initial_filing_days: 60,
          original_copies_required: 1,
          a05_response_working_days: 11,
          periodic_update_months: config.processing?.update_cycle_months ?? 6,
          major_change_notify_days: config.processing?.major_change_notify_days ?? 10,
        },
        max_administrative_penalty: "5% doanh thu năm trước tại Việt Nam hoặc 3 tỷ đồng",
        checklist,
      }, null, 2)
    : renderMarkdown(config, exemption, checklist);

  if (args.output) {
    fs.writeFileSync(args.output, outputText, "utf-8");
  } else {
    console.log(outputText);
  }
  return 0;
}

process.exitCode = main();
