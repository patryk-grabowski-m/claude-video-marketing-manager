"""Traffic and leads from GA4 per creative (utm_content = creative id). Counts only the goal events from
config.json -> goals.events (e.g. sign_up, generate_lead), nothing else.

  python ga4_report.py --days 30            # table: creative, source, sessions, engaged sessions, goal events
  python ga4_report.py --days 7 --json

Needs: pip install google-analytics-data
Access: a Google Cloud service account (JSON key) added in GA4 as Viewer (Admin -> Property access management).
.env: GA4_CREDENTIALS=<path to the JSON key>, GA4_PROPERTY_ID=<numeric property id, not G-XXXX>.
"""
import argparse, json, os, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ws as W


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    ws = W.find_ws(); C = W.config(ws)
    prop = str(W.env("GA4_PROPERTY_ID", ws) or C.get("analytics", {}).get("ga4_property_id", ""))
    if not prop.isdigit(): sys.exit("Set GA4_PROPERTY_ID in .env (GA4 -> Admin -> Property details -> property ID, a number).")
    cred = W.env("GA4_CREDENTIALS", ws)
    if not cred or not pathlib.Path(cred).exists(): sys.exit("Set GA4_CREDENTIALS in .env (path to the service account JSON key).")
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = cred
    try:
        from google.analytics.data_v1beta import BetaAnalyticsDataClient
        from google.analytics.data_v1beta.types import DateRange, Dimension, Metric, RunReportRequest, Filter, FilterExpression, FilterExpressionList
    except ImportError:
        sys.exit("Install the library: pip install google-analytics-data")
    client = BetaAnalyticsDataClient()
    camp = FilterExpression(filter=Filter(field_name="sessionCampaignName", string_filter=Filter.StringFilter(value=C["utm"]["utm_campaign"])))
    rng = [DateRange(start_date=f"{a.days}daysAgo", end_date="today")]
    dims = [Dimension(name="sessionManualAdContent"), Dimension(name="sessionSource")]
    rows = {}
    for r in client.run_report(RunReportRequest(property=f"properties/{prop}", dimensions=dims, date_ranges=rng, dimension_filter=camp,
                                                metrics=[Metric(name="sessions"), Metric(name="engagedSessions")])).rows:
        k = (r.dimension_values[0].value, r.dimension_values[1].value)
        rows[k] = {"creative": k[0], "source": k[1], "sessions": int(r.metric_values[0].value), "engaged": int(r.metric_values[1].value)}
    ev = C.get("goals", {}).get("events", [])
    if ev:
        only = FilterExpression(and_group=FilterExpressionList(expressions=[camp, FilterExpression(filter=Filter(
            field_name="eventName", in_list_filter=Filter.InListFilter(values=ev)))]))
        for r in client.run_report(RunReportRequest(property=f"properties/{prop}", dimensions=dims + [Dimension(name="eventName")], date_ranges=rng,
                                                    dimension_filter=only, metrics=[Metric(name="eventCount")])).rows:
            k = (r.dimension_values[0].value, r.dimension_values[1].value)
            row = rows.setdefault(k, {"creative": k[0], "source": k[1], "sessions": 0, "engaged": 0})
            row[r.dimension_values[2].value] = row.get(r.dimension_values[2].value, 0) + int(r.metric_values[0].value)
    rows = list(rows.values())
    for r in rows:
        for e in ev: r.setdefault(e, 0)
    if a.json: print(json.dumps(rows, ensure_ascii=False, indent=1)); return
    print(f"{'creative':38} {'source':12} {'sessions':>8} {'engaged':>8} " + " ".join(f"{e:>14}" for e in ev))
    for r in sorted(rows, key=lambda r: -r["sessions"]):
        print(f"{r['creative'][:38]:38} {r['source'][:12]:12} {r['sessions']:8} {r['engaged']:8} " + " ".join(f"{r[e]:14}" for e in ev))


if __name__ == "__main__":
    main()
