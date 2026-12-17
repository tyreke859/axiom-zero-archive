# Addendum 4 (written ~8:00 PM PST 2026-12-16, before fetching any ACS value)
Post hoc pattern (E153): differential (d_work_nf - d_res_nf) / national share working outside county of residence ~0.46 (1970-2000, n=4, r 0.96; partly circular since BEA's residence adjustment is benchmarked to census JTW).
LS-J (out-of-sample on ACS): using mean ratio 0.4635 (1970-2000), predicted national share working outside county of residence = diff/0.4635:
2010 0.1162 0.2507
2019 0.1109 0.2393
2021 0.1073 0.2316

PASS if ACS 1-year (B08007: (004)/001) is within +-2.5 percentage points of the prediction in BOTH 2010 and 2019. 2021 reported only (WFH counts as in-county in ACS; BEA post-2009 uses fixed 2008 outflow ratios, so a mismatch in 2021 is expected under circularity).
