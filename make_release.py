# -*- coding: utf-8 -*-
"""
프록시 자동 업데이트용 version.json 만들기 (내 PC에서 exe 를 빌드한 뒤 실행)

사용법 (예):
  python make_release.py 4.1 banwol4_x64.exe banwol4_x86.exe
  python make_release.py 4.1 banwol4_x64.exe            (64비트만 배포할 때)

하는 일:
  1) 각 exe 의 SHA-256 값을 계산하고
  2) 같은 폴더의 version.json 에서 proxy4 항목만 새 버전으로 고쳐 저장합니다.
GitHub 에는 exe 파일 → version.json 순서로 올립니다. (exe 는 저장소의 dist 폴더)
"""
import hashlib, json, os, sys

PRODUCT = "proxy4"
BASE = "https://raw.githubusercontent.com/sdypaperbanwol/attendance-desktop/main/dist/"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 1
    ver, x64 = sys.argv[1], sys.argv[2]
    x86 = sys.argv[3] if len(sys.argv) > 3 else None
    out = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "version.json")
    try:
        with open(out, encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        data = {}
    item = {"version": ver, "x64": {"url": BASE + os.path.basename(x64), "sha256": sha256(x64)}}
    if x86:
        item["x86"] = {"url": BASE + os.path.basename(x86), "sha256": sha256(x86)}
    data[PRODUCT] = item
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("저장:", out)
    print(json.dumps(item, ensure_ascii=False, indent=2))
    print("\n올리는 순서: 1) exe 파일(dist 폴더)  2) version.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
