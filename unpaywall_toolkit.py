"""Unpaywall Toolkit — find free PDFs for research papers by DOI."""

import requests
import csv
import json
import argparse
import time

BASE_URL = "https://api.unpaywall.org/v2"


class UnpaywallClient:
    def __init__(self, email: str):
        self.email = email
        self.session = requests.Session()

    def check(self, doi: str) -> dict:
        resp = self.session.get(f"{BASE_URL}/{doi}", params={"email": self.email})
        resp.raise_for_status()
        data = resp.json()
        best_oa = data.get("best_oa_location") or {}
        return {
            "doi": doi,
            "title": data.get("title", ""),
            "is_oa": data.get("is_oa", False),
            "oa_status": data.get("oa_status", "closed"),
            "pdf_url": best_oa.get("url_for_pdf", ""),
            "landing_url": best_oa.get("url_for_landing_page", ""),
            "source": best_oa.get("host_type", ""),
            "journal": data.get("journal_name", ""),
            "year": data.get("year"),
        }

    def batch_check(self, dois: list, delay: float = 0.5) -> list:
        results = []
        for doi in dois:
            try:
                results.append(self.check(doi))
            except Exception as e:
                results.append({"doi": doi, "error": str(e), "is_oa": False})
            time.sleep(delay)
        return results

    def export_csv(self, dois: list, filename: str = "unpaywall_results.csv"):
        results = self.batch_check(dois)
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["doi", "title", "is_oa", "oa_status",
                                                     "pdf_url", "journal", "year"])
            writer.writeheader()
            for r in results:
                writer.writerow({k: r.get(k, "") for k in writer.fieldnames})
        oa_count = sum(1 for r in results if r.get("is_oa"))
        print(f"Checked {len(results)} DOIs: {oa_count} open access, {len(results)-oa_count} closed")


def main():
    parser = argparse.ArgumentParser(description="Check if papers have free PDFs via Unpaywall")
    parser.add_argument("--doi", "-d", help="Single DOI to check")
    parser.add_argument("--file", "-f", help="File with DOIs (one per line)")
    parser.add_argument("--email", "-e", required=True, help="Your email (required by Unpaywall)")
    parser.add_argument("--csv", help="Export to CSV")
    args = parser.parse_args()

    client = UnpaywallClient(email=args.email)

    if args.doi:
        result = client.check(args.doi)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    elif args.file:
        with open(args.file) as f:
            dois = [line.strip() for line in f if line.strip()]
        if args.csv:
            client.export_csv(dois, args.csv)
        else:
            for r in client.batch_check(dois):
                status = "OA" if r.get("is_oa") else "CLOSED"
                print(f"[{status}] {r.get('doi','')} — {r.get('title','')[:60]}")
                if r.get("pdf_url"):
                    print(f"  PDF: {r['pdf_url']}")

if __name__ == "__main__":
    main()
