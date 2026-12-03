import pathlib, qrcode
url = input("Paste the Google Forms link: ").strip()
assert url.startswith("https://"), "The link must start with https://"
qrcode.make(url).save(pathlib.Path(__file__).resolve().parents[1] / "slides" / "qr.png")
input("Saved slides/qr.png. Rebuild the slides, then press Enter to close.")
