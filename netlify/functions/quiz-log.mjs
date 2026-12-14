// Logs one quiz completion to Airtable (table "Solar Quiz Completions" in the "Timeshare Exit Path - Quiz Log" base).
// The Airtable token lives only in the Netlify environment variable AIRTABLE_TOKEN
// (the same personal access token the Timeshare Exit Path site uses for this base). No contact details are sent.
const BASE = "appLuI4J6yE02fMGm";
const TABLE = "tblioQQlESosFAZTW";

const SIGNED = { "2w": "In the last 2 weeks", "1y": "Less than a year ago", "1-5y": "1 to 5 years ago", "5y+": "More than 5 years ago" };
const TYPE = { lease: "Lease", loan: "Loan", ppa: "PPA", unsure: "Not sure" };
const MISLED = { yes: "Yes", no: "No", unsure: "Not sure" };
const clip = (v, n = 200) => (typeof v === "string" ? v.slice(0, n) : "");

export default async (req) => {
  if (req.method !== "POST") return new Response("Method not allowed", { status: 405 });
  const token = process.env.AIRTABLE_TOKEN;
  if (!token) return new Response("Not configured", { status: 503 });
  let d;
  try { d = JSON.parse(await req.text()); } catch { return new Response("Bad JSON", { status: 400 }); }
  if (!SIGNED[d.signed] || !TYPE[d.type] || !MISLED[d.misled]) return new Response("Bad answers", { status: 400 });

  const fields = {
    "Submitted At": new Date().toISOString(),
    Page: clip(d.page, 120).replace(/[^a-z0-9-]/g, ""),
    Signed: SIGNED[d.signed],
    Financing: TYPE[d.type],
    Misled: MISLED[d.misled],
    "Answer Code": [d.signed, d.type, d.misled].join("_"),
    Device: d.mobile ? "Mobile" : "Desktop",
    Referrer: clip(d.ref),
    "UTM Source": clip(d.utm_source, 100),
    "UTM Medium": clip(d.utm_medium, 100),
    "UTM Campaign": clip(d.utm_campaign, 150),
    "Partner Result": "Unknown",
  };
  const r = await fetch(`https://api.airtable.com/v0/${BASE}/${TABLE}`, {
    method: "POST",
    headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
    body: JSON.stringify({ records: [{ fields }] }),
  });
  return new Response(r.ok ? "ok" : "airtable error", { status: r.ok ? 200 : 502 });
};

export const config = { path: "/api/quiz-log" };
