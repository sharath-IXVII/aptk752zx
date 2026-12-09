"""Independent re-check of the queue: reads the numbers back out of each hook text (not from the
generator's variables), recomputes the answer a second way, and compares with the stored answer.
  python -m tools.ece_queue.verify  -> prints a report; exit code 1 on any mismatch."""
import json, math, re, sys
from pathlib import Path

SI = {"T": 1e12, "G": 1e9, "M": 1e6, "k": 1e3, "": 1, "m": 1e-3, "µ": 1e-6, "n": 1e-9, "p": 1e-12}


def val(s):  # '4.7 kΩ' -> 4700
    m = re.match(r"\s*(-?[\d.]+)\s*([TGMkmµnp]?)", s)
    return float(m.group(1)) * SI[m.group(2)]


def nums(s):
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s)]


def close(a, b, tol=0.012):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-15)


def first_num_with_unit(ans):
    m = re.search(r"(-?[\d.]+)\s*([TGMkmµnp]?)(Ω|A|V|Hz|F|s|W|J|bps|N)\b", ans)
    return float(m.group(1)) * SI[m.group(2)] if m else None


CHECKS = []


def check(prefix):
    def deco(fn):
        CHECKS.append((prefix, fn)); return fn
    return deco


@check("dig_notchain_")
def _(h, a):
    n, x = nums(h)[:2]; return a.endswith(str(int(x if n % 2 == 0 else 1 - x)))


@check("dig_mod_")
def _(h, a):
    mod, start, clk = [abs(x) for x in nums(h)[:3]]; return a.startswith(f"State = {int((start + clk) % mod)} ")


@check("dig_ffcount_")
def _(h, a):
    top = nums(h)[-1]; return a.startswith(f"{math.ceil(math.log2(top + 1))} ")


@check("dig_bin_")
def _(h, a):
    return a == str(int(re.search(r"Convert (\d+)", h).group(1), 2))


@check("ana_diode_")
def _(h, a):
    v = nums(h)[0]; r = val(re.search(r"([\d.]+ ?[kM]?)Ω", h).group(1)); return close((v - 0.7) / r, first_num_with_unit(a))


@check("ana_rcfc_")
def _(h, a):
    r = val(re.search(r"R = ([\d.]+ ?[kM]?)Ω", h).group(1)); c = val(re.search(r"C = ([\d.]+ ?[mµnp]?)F", h).group(1))
    return close(1 / (2 * math.pi * r * c), first_num_with_unit(a))


@check("net_div_")
def _(h, a):
    v = nums(h)[0]; rs = [val(x) for x in re.findall(r"([\d.]+ ?[kM]?)Ω", h)]; return close(v * rs[1] / (rs[0] + rs[1]), first_num_with_unit(a))


@check("net_sp_")
def _(h, a):
    v, r1, r2, r3 = nums(h)[:4]; return close(v / (r1 + r2 * r3 / (r2 + r3)), first_num_with_unit(a))


@check("net_mpt_")
def _(h, a):
    v, r = nums(h)[:2]; return close(v * v / (4 * r), first_num_with_unit(a))


@check("net_fuse_")
def _(h, a):
    p, fuse, v = nums(h)[:3]; return a.startswith("Yes") == (p / v > fuse)


@check("com_qam_bits_")
def _(h, a):
    return a.startswith(f"{int(math.log2(nums(h)[0]))} bits")


@check("com_shannon_")
def _(h, a):
    b = val(re.search(r"Bandwidth ([\d.]+ ?[kMG]?)Hz", h).group(1)); snr = nums(h)[-1]
    return close(b * math.log2(1 + 10 ** (snr / 10)), first_num_with_unit(a))


@check("com_alias_")
def _(h, a):
    f = val(re.search(r"A ([\d.]+ ?[kM]?)Hz", h).group(1)); fs = val(re.search(r"sampled at ([\d.]+ ?[kM]?)Hz", h).group(1))
    fa = abs(f - round(f / fs) * fs); return close(fa, first_num_with_unit(a))


@check("com_fm_")
def _(h, a):
    df, fm = [val(x) for x in re.findall(r"([\d.]+ ?[kM]?)Hz", h)]; return close(2 * (df + fm), first_num_with_unit(a))


@check("mic_addr_")
def _(h, a):
    n = 2 ** int(nums(h)[0]); u = {"GB": 2 ** 30, "MB": 2 ** 20, "KB": 2 ** 10, "bytes": 1}; q, unit = a.split()
    return int(q) * u[unit] == n


@check("mic_pipe_")
def _(h, a):
    k, n = nums(h)[:2]; return a.startswith(f"{int(k + n - 1)} cycles")


@check("mem_chips_")
def _(h, a):
    cw, cb, tw, tb = nums(h)[:4]; return a == f"{int(tw / cw * tb / cb)} chips"


@check("pow_ns_")
def _(h, a):
    p, f = nums(h)[:2]; return close(120 * f / p, nums(a)[0])


@check("pow_buck_")
def _(h, a):
    vin, d = nums(h)[:2]; return close(vin * d / 100, nums(a)[0])


@check("pow_xfmr_")
def _(h, a):
    vp = val(re.search(r"([\d.]+ ?k?)V primary", h).group(1)); n1, n2 = nums(h)[-2:]; return close(vp * n2 / n1, first_num_with_unit(a))


@check("em_lambda_")
def _(h, a):
    f = val(re.search(r"a ([\d.]+ ?[kMG]?)Hz", h).group(1)); m = re.search(r"([\d.]+) ?([MkmµcG]?)m\b", a)
    return close(3e8 / f, float(m.group(1)) * {**SI, "c": 1e-2}.get(m.group(2), 1))


@check("em_vswr_")
def _(h, a):
    z0, zl = nums(h)[:2]; g = (zl - z0) / (zl + z0); v = (1 + abs(g)) / (1 - abs(g)); return close(v, nums(a)[-1])


@check("vlsi_slack_")
def _(h, a):
    t, tcq, tl, ts = nums(h)[:4]; return close(t - tcq - tl - ts, nums(a)[0], 0.02) or abs(t - tcq - tl - ts - nums(a)[0]) < 1e-6


@check("ctl_routh_")
def _(h, a):
    an, bn = nums(h)[0], nums(h)[1]; return a == f"0 < K < {int(an * bn)}"


@check("x_hamm_")
def _(h, a):
    m = nums(h)[-1]; p = 0
    while 2 ** p < m + p + 1: p += 1
    return a.startswith(f"{p} parity")


@check("x_amdahl_")
def _(h, a):
    p, n = nums(h)[:2]; return close(1 / ((1 - p / 100) + p / 100 / n), nums(a)[0])


def main(path="state/ece_feed_queue.json"):
    q = json.loads(Path(path).read_text()); bad, checked = [], 0
    for x in q:
        for pre, fn in CHECKS:
            if x["id"].startswith(pre):
                checked += 1
                try:
                    ok = fn(x["beats"][0]["show"], x["answer"])
                except Exception as e:
                    ok = False; print("error", x["id"], e)
                if not ok:
                    bad.append(f'{x["id"]}: hook "{x["beats"][0]["show"]}" answer "{x["answer"]}"')
    from . import cprog
    bad += cprog.verify(); c_n = len(cprog.PROGRAMS)
    print(f"re-derived {checked} numerical answers independently, compiled+ran {c_n} C programs")
    for b in bad:
        print("MISMATCH", b)
    return not bad


if __name__ == "__main__":
    sys.exit(0 if main(*sys.argv[1:2]) else 1)
