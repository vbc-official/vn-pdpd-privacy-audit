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
    deletion_sla_hours?: number;
  };
  third_parties?: ThirdPartyInfo[];
  cross_border_transfer?: CrossBorderInfo;
}

interface DpiaChecklistItem {
  id: string;
  article: string;
  requirement: string;
  status: "READY" | "ACTION_REQUIRED";
  details: string;
}

const __filename = fileURLToPath(import.meta.url);
const __scriptDir = path.dirname(__filename);

function printHelp(): void {
  const helpText = [
    "Vietnam PDPD DPIA & Cross-Border Transfer Generator (Decree 13/2023/ND-CP)",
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
  const defaultInput = path.resolve(__scriptDir, "..", "templates", "sample-app-config.json");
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

function buildDpiaChecklist(config: AppConfig): DpiaChecklistItem[] {
  const org = config.organization ?? {};
  const proc = config.processing ?? {};
  const xb = config.cross_border_transfer ?? {};
  const thirdParties = config.third_parties ?? [];

  const items: DpiaChecklistItem[] = [
    {
      id: "DPIA-01",
      article: "Article 24.1.a",
      requirement: "Controller & DPO Identity (Ben kiem soat & Bo phan bao ve du lieu)",
      status: org.name && org.tax_id && org.dpo_email ? "READY" : "ACTION_REQUIRED",
      details: `${org.name ?? "Missing"} (MST: ${org.tax_id ?? "Missing"}) - DPO: ${org.dpo_name ?? "Missing"} (${org.dpo_email ?? "Missing"})`,
    },
    {
      id: "DPIA-02",
      article: "Article 24.1.b",
      requirement: "Processing Purposes & Data Categories (Muc dich & Loai du lieu)",
      status: (proc.purposes?.length ?? 0) > 0 && (config.data_categories?.basic?.length ?? 0) > 0 ? "READY" : "ACTION_REQUIRED",
      details: `Purposes: ${proc.purposes?.length ?? 0}; Basic fields: ${config.data_categories?.basic?.length ?? 0}; Sensitive fields: ${config.data_categories?.sensitive?.length ?? 0}`,
    },
    {
      id: "DPIA-03",
      article: "Article 24.1.c",
      requirement: "Technical & Organizational Safeguards (Bien phap bao mat)",
      status: (proc.methods?.length ?? 0) > 0 ? "READY" : "ACTION_REQUIRED",
      details: (proc.methods ?? []).join("; ") || "No security methods documented",
    },
    {
      id: "DPIA-04",
      article: "Article 24.1.d",
      requirement: "Retention & 72h Deletion SLA (Luu tru & Xoa du lieu)",
      status: typeof proc.retention_months === "number" && (proc.deletion_sla_hours ?? 999) <= 72 ? "READY" : "ACTION_REQUIRED",
      details: `Retention: ${proc.retention_months ?? "N/A"} months; Deletion SLA: ${proc.deletion_sla_hours ?? "N/A"} hours`,
    },
    {
      id: "DPIA-05",
      article: "Article 24.2",
      requirement: "60-Day Filing with A05 (Nop ho so DPIA trong 60 ngay)",
      status: "READY",
      details: "Submit 01 original dossier to A05 (Ministry of Public Security) within 60 days of processing start.",
    },
  ];

  if (xb.enabled) {
    const allDpaSigned = thirdParties.every((tp) => tp.dpa_signed === true);
    items.push({
      id: "XB-01",
      article: "Article 25",
      requirement: "Cross-Border Transfer Impact Assessment (Chuyen du lieu ra nuoc ngoai)",
      status: xb.a05_filing_prepared && allDpaSigned && (xb.destination_countries?.length ?? 0) > 0 ? "READY" : "ACTION_REQUIRED",
      details: `Destinations: ${(xb.destination_countries ?? []).join(", ") || "None"}; DPAs signed: ${allDpaSigned}; A05 prepared: ${Boolean(xb.a05_filing_prepared)}`,
    });
  }

  return items;
}

function renderMarkdown(config: AppConfig, items: DpiaChecklistItem[]): string {
  const org = config.organization ?? {};
  const lines = [
    "# HO SO DANH GIA TAC DONG XU LY DU LIEU CA NHAN (DPIA)",
    "",
    `- **To chuc**: ${org.name ?? "N/A"} (MST: ${org.tax_id ?? "N/A"})`,
    `- **Website**: ${org.website ?? "N/A"}`,
    `- **DPO**: ${org.dpo_name ?? "N/A"} (${org.dpo_email ?? "N/A"})`,
    `- **Ung dung**: ${config.application?.name ?? "N/A"} (${config.application?.estimated_subjects ?? "N/A"} chu the du lieu)`,
    "",
    "## Danh muc kiem tra tuan thu (Article 24 & 25 - Nghi dinh 13/2023/ND-CP)",
    "",
    "| ID | Dieu khoan | Yeu cau | Trang thai | Chi tiet |",
    "| --- | --- | --- | --- | --- |",
  ];

  for (const item of items) {
    lines.push(`| ${item.id} | ${item.article} | ${item.requirement} | **${item.status}** | ${item.details} |`);
  }

  lines.push("");
  lines.push("## Luu y phap ly (Nghi dinh 30/2020/ND-CP & Cuc A05)");
  lines.push("- Ho so DPIA va Ho so chuyen du lieu ra nuoc ngoai phai duoc luu tru tai doanh nghiep va nop 01 ban goc cho Cuc A05 (Bo Cong an) trong vong 60 ngay ke tu ngay bat dau xu ly/chuyen du lieu.");
  lines.push("- Cap nhat ho so trong vong 10 ngay neu co thay doi ve muc dich, loai du lieu hoac ben nhan du lieu o nuoc ngoai.");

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
  const checklist = buildDpiaChecklist(config);

  const outputText = args.format === "json"
    ? JSON.stringify({ organization: config.organization?.name ?? "Unknown", checklist }, null, 2)
    : renderMarkdown(config, checklist);

  if (args.output) {
    fs.writeFileSync(args.output, outputText, "utf-8");
  } else {
    console.log(outputText);
  }
  return 0;
}

process.exitCode = main();
