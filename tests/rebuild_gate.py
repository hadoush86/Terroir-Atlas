"""Rebuild gate: a rebuild must leave every published page exactly as it is. Runs on a scratch copy, never on the repository.

1. The routine rebuild and every other text step that is safe to repeat run for real, in a row; every page file must
   come out byte for byte as published.
2. The first-pass steps (region, wine, sommelier files) must refuse to run, see pipeline/src/published.py.
A page corrected only in data/, or only in its source, fails here: the next rebuild would bring the older text back.
It cannot see a page whose source and data were both put back; tests/page_lock.py does that.

Run: python3 tests/rebuild_gate.py
"""
import json, os, pathlib, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
ROUTINE = ['build_curated', 'p4_gaps', 'build_grape_guides', 'build_planted']
SAFE = """batch5_italy batch6_france batch7_germany_austria batch8_portugal_greece batch11_spain_italy t3_france t3_italy t3_spain t3_marino
t3_leftovers t3_land t3_rhone t3_rules t4_france muscadet_subareas english_search_names colour_labels ro_labels clean_english t5_bordeaux_rhone t5_burgundy t5_italy t5_grapes t5_new_world t5_south2 t5_usa2 t5_iberia2 t5_italy2 t5_france2 t5_de_at t5_east2 t5_france3 t5_italy3 t5_iberia3 t5_usa3 t5_oceania3 t5_south3 t5_europe3 t5_france4 t5_italy4 t5_iberia4 t5_usa4 t5_oceania4 t5_south4 t5_europe4 t5_france5 t5_italy5 t5_iberia5 t5_cee5 t5_med5 t5_na5 t5_south5 t6_france6 t6_italy6 t6_iberia6 t6_cee6 t6_med6 t6_na6 t6_south6 t7_france7 t7_italy7 t7_iberia_eu7 t7_cee_med_asia7 t7_na7 t7_south7 t8_fr_gc1 t8_fr_gc2 t8_fr_bgv t8_fr_bdx_sw t8_fr_bj_loire t8_fr_rhone_south_crem t9_fr_g48 t9_fr_g49 t9_fr_g50 t9_fr_g51 t9_fr_g52 t9_fr_g53 t9_fr_g54 t10_es_g55 t10_iberia_g56 t10_at_be_cy_g57 t10_gr_g58 t10_hu_sk_g59 t10_cz_hr_si_g60 t10_ro_g61 t10_bg1_g62 t10_bg2_g63 t11_it1_g64 t11_it2_g65 t11_it3_g66 t11_it4_g67 t11_it5_g68 t11_it6_g69 t11_it7_g70 t11_it8_g71 t11_it9_g72 t11_it10_g73 t11_it11_g74 t11_it12_g75 t11_it13_g76 t11_it14_g77 t11_it15_g78 t11_it16_g79 t11_it17_g80 t12_eu1_g81 t12_eu2_g82 t12_eu3_g83 t12_eu4_g84 t12_eu5_g85 t12_eu6_g86 t12_eu7_g87 t12_eu8_g88 t12_eu9_g89 t12_eu10_g90 t12_eu11_g91 t12_eu12_g92 t12_eu13_g93 t12_eu14_g94 t12_eu15_g95 t12_eu16_g96 t13_us1_g97 t13_us2_g98 t13_us3_g99 t13_us4_g100 t13_us5_g101 t13_us6_g102 t13_us7_g103 t13_us8_g104 t13_fr1_g105 t13_fr2_g106 t13_fr3_g107 t13_fr4_g108 t13_fr5_g109 t13_fr6_g110 t13_fr7_g111 t13_fr8_g112 t13_fr9_g113 t13_fr10_g114 t13_fr11_g115 t13_fr12_g116 t13_fr13_g117 t13_fr14_g118 t13_fr15_g119 t13_fr16_g120 t13_fr17_g121 t13_fr18_g122 t13_fr19_g123 t13_fr20_g124 t13_fr21_g125 t13_fr22_g126 t13_fr23_g127 t13_fr24_g128 t13_fr25_g129 t13_fr26_g130 t13_fr27_g131 t13_fr28_g132 t13_fr29_g133 t13_fr30_g134 t13_fr31_g135 t13_fr32_g136 t13_fr33_g137 t13_fr34_g138 t13_fr35_g139 t13_fr36_g140 t13_fr37_g141 t13_fr38_g142 t13_fr39_g143 t13_fr40_g144 t13_fr41_g145 t13_fr42_g146 t13_fr43_g147 t13_fr44_g148 t13_fr45_g149 t13_fr46_g150 t13_fr47_g151 t13_fr48_g152 t13_fr49_g153 t13_fr50_g154 t13_fr51_g155 t13_fr52_g156 t13_fr53_g157 t13_fr54_g158 t13_fr55_g159 t14_fr_entre_deux_mers t15_grape_area_links t16_legal_limits t13_fr56_g160 t13_fr57_g161 t13_fr58_g162 t13_fr59_g163 t13_fr60_g164 t13_fr61_g165 t13_fr62_g166 t13_fr63_g167 t13_fr64_g168 t13_fr65_g169 t13_za1_g170 t13_za2_g171 t13_za3_g172 t13_za4_g173 t13_za5_g174 t13_za6_g175 t13_ar1_g176 t13_ar2_g177 t13_ar_huaco_g178 t13_ar3_g180 t13_ar4_g181 t13_cl1_g182 t13_cl2_g183 t13_cl3_g184 t13_cl4_g185 t13_ch1_g186 t13_ch2_g187 t13_ch3_g188 t13_au1_g189 t13_au2_g190 t13_au3_g191 t13_rs1_g192 t13_rs_parents_g194 t13_rs_vinogorja_g195 t13_rs2_g196 t13_rs3_g197 t13_rs4_g198 t13_li_g199 t13_br_g200 t13_md_g201 t13_nz_g202 t13_ge1_g203 t13_ge2_g204 t13_ua_tr_g205 t13_al1_g206 t13_al2_g207 t13_fr_1er1_g208 t13_fr_1er2_g209 t13_fr_cdb_g210 t13_fr_macon_g211 t13_fr_final_g212 t13_levant_g213 t13_us_pack09_g214 t13_fr_medoc_blanc_g215 t17_p2_polish audit_p0 official_colours style_lists
main_grapes_eu grape_codes_fix p3_pins p5_labels p6_pins_langhe p7_island_pins p8_minors p9_photo_pins audit_p1_pins vintage_notes rule_notes ge_styles at_dac fr_tiers
it_tiers pt_tiers es_tiers eu_tiers group_b_grapes group_c_resync group_d_fr1 group_d_fr2 group_d_fr3 group_d_1 group_d_2 group_d_3 group_d_last group_e p2_group_a p2_group_b build_country_grapes climate_vineyards r2_wine_data sync_web_group_a""".split()
# at least these must refuse; every other step that carries the stop is checked too
MUST_REFUSE = {'build_wines', 'spec_sommelier', 'build_regions', 'build_grapes', 'data_gaps', 'add_es_us_au', 'spec_grape_names', 'it_disciplinari', 'audit_fixes'}
SKIP_DIRS = {'data/web/tiles', 'data/web/thumbs', 'data/tiles', 'data/boundaries', 'data/sources'}


def copy(dst):
    for top in ('pipeline/src', 'pipeline/config', 'pipeline/content', 'pipeline/text', 'tools', 'data'):
        for d, dirs, files in os.walk(ROOT / top):
            rel = os.path.relpath(d, ROOT)
            (dst / rel).mkdir(parents=True, exist_ok=True)
            for x in list(dirs):
                if x == '__pycache__': dirs.remove(x)
                elif f'{rel}/{x}' in SKIP_DIRS: dirs.remove(x); os.symlink(ROOT / rel / x, dst / rel / x)
            for f in files:
                shutil.copyfile(f'{d}/{f}', dst / rel / f)
    os.symlink(ROOT / 'pipeline/raw', dst / 'pipeline/raw')  # read only: no step listed here writes to it, and main() checks


def newest(root):
    return max((os.stat(os.path.join(d, f)).st_mtime_ns for d, _, files in os.walk(root) for f in files), default=0)


def snapshot(root):
    out = {}
    for d, dirs, files in os.walk(root / 'data'):
        dirs[:] = [x for x in dirs if not os.path.islink(f'{d}/{x}')]
        for f in files:
            if f.endswith('.json'):
                out[os.path.relpath(f'{d}/{f}', root)] = pathlib.Path(d, f).read_bytes()
    return out


def first_change(a, b, at=''):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in {**a, **b}:
            if a.get(k) != b.get(k):
                return first_change(a.get(k), b.get(k), f'{at}.{k}')
    return f'{at}: now {json.dumps(a, ensure_ascii=False)[:110]} / after a rebuild {json.dumps(b, ensure_ascii=False)[:110]}'


def compare(step, now, after, bad):
    diff = sorted(k for k in {**now, **after} if now.get(k) != after.get(k))
    if diff:
        bad.append(f'{step} would change {len(diff)} published files:')
        for k in diff[:6]:
            if k not in after: bad.append(f'    {k}: would be deleted')
            elif k not in now: bad.append(f'    {k}: would be added')
            else: bad.append(f'    {k}{first_change(json.loads(now[k]), json.loads(after[k]))}')
    return bool(diff)


def main():
    env = {k: v for k, v in os.environ.items() if k != 'TERROIR_FULL_REBUILD'}
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    bad = []; raw0 = newest(ROOT / 'pipeline/raw')
    stopped = {p.stem for p in (ROOT / 'pipeline/src').glob('*.py') if 'base_step(__file__)' in p.read_text('utf8')}
    for s in sorted(MUST_REFUSE - stopped): bad.append(f'{s}.py has lost its stop (pipeline/src/published.py)')
    with tempfile.TemporaryDirectory(prefix='rebuild-gate-') as tmp:
        tmp = pathlib.Path(tmp); copy(tmp)
        now = snapshot(tmp)
        for s in ROUTINE + SAFE + sorted(stopped):  # all in a row, as a rebuild would
            r = subprocess.run([sys.executable, f'pipeline/src/{s}.py'], cwd=tmp, env=env, capture_output=True, text=True, timeout=120)
            if s in stopped and (r.returncode == 0 or 'stopped, nothing was changed' not in r.stderr):
                bad.append(f'{s}.py did not refuse to run')
            elif s not in stopped and r.returncode:
                bad.append(f'{s}.py failed: {(r.stderr.strip().splitlines() or ["no message"])[-1][:200]}')
            if s in ROUTINE:
                after = snapshot(tmp)
                if compare(f'{s}.py', now, after, bad): now = after
        compare('the other steps, run after them,', now, snapshot(tmp), bad)
    if newest(ROOT / 'pipeline/raw') != raw0: bad.append('a step wrote into pipeline/raw')
    if bad:
        print('rebuild gate FAILED: a rebuild would not give the published pages', *bad, sep='\n'); sys.exit(1)
    print(f'rebuild gate: {len(ROUTINE + SAFE)} steps rerun on a copy, all {len(now)} files as published; {len(stopped)} first-pass steps refuse to run')


if __name__ == '__main__':
    main()
