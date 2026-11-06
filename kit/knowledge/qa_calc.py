#!/usr/bin/env python3
"""Kalkulator test management untuk skillset QA Lead di kit ini (ISTQB CTAL-TM v3.0 / CTFL v4.0.1).

Tujuan: menghindari salah aritmetika pada hitungan yang sering dipakai Lead.
Rumus three-point, rasio, ekstrapolasi, dan cost of quality mengikuti silabus.
Ambang risk band adalah USULAN (praktik) dan harus disepakati dengan stakeholder.

Contoh:
  python3 knowledge/qa_calc.py three-point 6 9 18
  python3 knowledge/qa_calc.py ratio --dev 600 --dev-part 3 --test-part 2
  python3 knowledge/qa_calc.py extrapolate 12 14 16
  python3 knowledge/qa_calc.py risk --likelihood 4 --impact 5
  python3 knowledge/qa_calc.py coq --prevention 180 --appraisal 500 --internal 200 --external 4000 --before 40 --after 5
  python3 knowledge/qa_calc.py progress --planned 200 --executed 120 --passed 100 --failed 12 --blocked 5 --skipped 3
  python3 knowledge/qa_calc.py ddp --before 45 --after 5
Tambahkan --json SEBELUM nama subcommand untuk keluaran JSON, mis.: python3 knowledge/qa_calc.py --json ddp --before 45 --after 5
"""
import argparse
import json
import math
import sys


def _out(args, data, text):
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(text)


def cmd_three_point(args):
    a, m, b = args.a, args.m, args.b
    if not (a <= m <= b):
        sys.exit("Error: syarat a <= m <= b (optimis <= paling mungkin <= pesimis).")
    e = (a + 4 * m + b) / 6
    sd = (b - a) / 6
    data = {"E": e, "SD": sd, "low": e - sd, "high": e + sd}
    _out(args, data, f"E = (a + 4m + b)/6 = {e:.2f}\nSD = (b - a)/6 = {sd:.2f}\n"
                     f"Rentang 1 SD: {e - sd:.2f} s.d. {e + sd:.2f}")


def cmd_three_point_sum(args):
    vals = args.values
    if len(vals) % 3 != 0 or not vals:
        sys.exit("Error: beri kelipatan 3 angka (a m b untuk tiap tugas).")
    es, sds = [], []
    for i in range(0, len(vals), 3):
        a, m, b = vals[i:i + 3]
        if not (a <= m <= b):
            sys.exit(f"Error: tugas ke-{i // 3 + 1} melanggar a <= m <= b.")
        es.append((a + 4 * m + b) / 6)
        sds.append((b - a) / 6)
    total_e = sum(es)
    total_sd = math.sqrt(sum(s * s for s in sds))  # asumsi tugas independen [Praktik]
    data = {"tasks": len(es), "E_total": total_e, "SD_total": total_sd,
            "note": "SD gabungan = akar jumlah kuadrat, mengasumsikan tugas independen (praktik, bukan silabus)"}
    _out(args, data, f"Jumlah tugas: {len(es)}\nE total = {total_e:.2f}\n"
                     f"SD gabungan = {total_sd:.2f} (asumsi independen)\n"
                     f"Rentang 1 SD: {total_e - total_sd:.2f} s.d. {total_e + total_sd:.2f}")


def cmd_ratio(args):
    if args.dev_part <= 0 or args.test_part < 0:
        sys.exit("Error: dev-part harus > 0 dan test-part >= 0.")
    test = args.dev * args.test_part / args.dev_part
    data = {"dev_effort": args.dev, "ratio": f"{args.dev_part}:{args.test_part}", "test_effort": test}
    _out(args, data, f"Rasio dev:test = {args.dev_part}:{args.test_part}; effort dev = {args.dev:g}\n"
                     f"Estimasi effort test = {test:.2f}")


def cmd_extrapolate(args):
    vals = args.values
    avg = sum(vals) / len(vals)
    data = {"n": len(vals), "average": avg, "values": vals}
    _out(args, data, f"Rata-rata dari {len(vals)} iterasi = {avg:.2f} (estimasi iterasi berikutnya)")


LEVELS = [("Very Low", 1), ("Low", 2), ("Medium", 3), ("High", 4), ("Very High", 5)]


def band(score, high, medium):
    if score >= high:
        return "High"
    if score >= medium:
        return "Medium"
    return "Low"


def cmd_risk(args):
    for name, v in (("likelihood", args.likelihood), ("impact", args.impact)):
        if not 1 <= v <= 5:
            sys.exit(f"Error: {name} harus 1-5 (1=Very Low ... 5=Very High).")
    score = args.likelihood * args.impact
    b = band(score, args.high, args.medium)
    data = {"likelihood": args.likelihood, "impact": args.impact, "score": score, "band": b,
            "thresholds": {"high_from": args.high, "medium_from": args.medium},
            "note": "Ambang adalah usulan, harus disepakati stakeholder. Level = rating ordinal relatif."}
    _out(args, data, f"Skor = L x I = {args.likelihood} x {args.impact} = {score}\n"
                     f"Band: {b} (High >= {args.high}, Medium >= {args.medium}; ambang usulan, sepakati dgn stakeholder)")


def cmd_coq(args):
    savings = args.external - (args.appraisal + args.internal)
    total = None
    if args.before is not None and args.after is not None:
        total = (args.prevention + args.appraisal * args.before) + \
                (args.internal * args.before + args.external * args.after)
    data = {"average_savings_per_defect": savings, "total_cost_of_quality": total,
            "inputs": {"prevention": args.prevention, "appraisal": args.appraisal,
                       "internal": args.internal, "external": args.external,
                       "defects_before_release": args.before, "defects_after_release": args.after}}
    text = (f"Average Savings per Defect = external - (appraisal + internal) = "
            f"{args.external:g} - ({args.appraisal:g} + {args.internal:g}) = {savings:g}")
    if total is not None:
        text += (f"\nTotal CoQ = (prevention + appraisal x before) + (internal x before + external x after) = {total:g}")
    else:
        text += "\n(Total CoQ tidak dihitung: beri --before dan --after untuk menghitungnya)"
    _out(args, data, text)


def cmd_progress(args):
    p = args.planned
    if p <= 0:
        sys.exit("Error: planned harus > 0.")
    executed = args.executed
    accounted = args.passed + args.failed + args.blocked + args.skipped
    pct = lambda x: round(100 * x / p, 1)
    data = {"planned": p, "executed_pct": pct(executed), "passed_pct": pct(args.passed),
            "failed_pct": pct(args.failed), "blocked_pct": pct(args.blocked),
            "skipped_pct": pct(args.skipped),
            "not_yet_run": p - executed,
            "pass_rate_of_executed_pct": round(100 * args.passed / executed, 1) if executed else None}
    warn = ""
    if args.passed + args.failed > executed:
        warn = "\nPERINGATAN: passed + failed > executed. Periksa data."
    if accounted > p:
        warn += "\nPERINGATAN: total status > planned. Periksa data."
    text = (f"Planned: {p}\nExecuted: {executed} ({pct(executed)}%)\nPassed: {args.passed} ({pct(args.passed)}%)\n"
            f"Failed: {args.failed} ({pct(args.failed)}%)\nBlocked: {args.blocked} ({pct(args.blocked)}%)\n"
            f"Skipped: {args.skipped} ({pct(args.skipped)}%)\nBelum dijalankan: {p - executed}")
    if executed:
        text += f"\nPass rate dari yang dieksekusi: {data['pass_rate_of_executed_pct']}%"
    _out(args, data, text + warn)


def cmd_ddp(args):
    total = args.before + args.after
    if total <= 0:
        sys.exit("Error: total defect harus > 0.")
    ddp = 100 * args.before / total
    data = {"before_release": args.before, "after_release": args.after, "DDP_pct": ddp}
    _out(args, data, f"DDP = before / (before + after) = {args.before} / {total} = {ddp:.1f}%\n"
                     "(DDP = definisi standar; silabus CTAL-TM menyebut DDP sebagai metrik efektivitas)")


def build_parser():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="keluaran JSON")
    sp = p.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("three-point", help="Three-point estimation: E=(a+4m+b)/6, SD=(b-a)/6")
    s.add_argument("a", type=float, help="optimis")
    s.add_argument("m", type=float, help="paling mungkin")
    s.add_argument("b", type=float, help="pesimis")
    s.set_defaults(func=cmd_three_point)

    s = sp.add_parser("three-point-sum", help="Jumlahkan banyak tugas: a1 m1 b1 a2 m2 b2 ...")
    s.add_argument("values", type=float, nargs="+")
    s.set_defaults(func=cmd_three_point_sum)

    s = sp.add_parser("ratio", help="Estimasi berbasis rasio dev:test")
    s.add_argument("--dev", type=float, required=True, help="effort pengembangan")
    s.add_argument("--dev-part", type=float, required=True, help="bagian dev pada rasio (mis. 3)")
    s.add_argument("--test-part", type=float, required=True, help="bagian test pada rasio (mis. 2)")
    s.set_defaults(func=cmd_ratio)

    s = sp.add_parser("extrapolate", help="Rata-rata effort iterasi sebelumnya")
    s.add_argument("values", type=float, nargs="+")
    s.set_defaults(func=cmd_extrapolate)

    s = sp.add_parser("risk", help="Skor risiko L x I (skala 1-5) dan band usulan")
    s.add_argument("--likelihood", type=int, required=True)
    s.add_argument("--impact", type=int, required=True)
    s.add_argument("--high", type=int, default=15, help="ambang High (default 15, usulan)")
    s.add_argument("--medium", type=int, default=8, help="ambang Medium (default 8, usulan)")
    s.set_defaults(func=cmd_risk)

    s = sp.add_parser("coq", help="Cost of quality dan average savings per defect")
    s.add_argument("--prevention", type=float, default=0)
    s.add_argument("--appraisal", type=float, required=True)
    s.add_argument("--internal", type=float, required=True)
    s.add_argument("--external", type=float, required=True)
    s.add_argument("--before", type=float, default=None, help="jumlah defect sebelum rilis")
    s.add_argument("--after", type=float, default=None, help="jumlah defect setelah rilis")
    s.set_defaults(func=cmd_coq)

    s = sp.add_parser("progress", help="Persentase progres eksekusi test")
    s.add_argument("--planned", type=int, required=True)
    s.add_argument("--executed", type=int, required=True)
    s.add_argument("--passed", type=int, default=0)
    s.add_argument("--failed", type=int, default=0)
    s.add_argument("--blocked", type=int, default=0)
    s.add_argument("--skipped", type=int, default=0)
    s.set_defaults(func=cmd_progress)

    s = sp.add_parser("ddp", help="Defect Detection Percentage")
    s.add_argument("--before", type=float, required=True)
    s.add_argument("--after", type=float, required=True)
    s.set_defaults(func=cmd_ddp)
    return p


def main():
    args = build_parser().parse_args()
    if args.cmd == "coq" and (args.before is None) != (args.after is None):
        sys.exit("Error: --before dan --after harus diberikan bersamaan, atau keduanya dihilangkan.")
    args.func(args)


if __name__ == "__main__":
    main()
