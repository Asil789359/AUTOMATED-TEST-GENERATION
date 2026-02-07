#!/usr/bin/env python3
"""
Autonomous Test Generation Platform

CLI entry point to analyze a web application and generate end-to-end tests.
"""

import argparse
import sys
from crawler import crawl_application
from analyzer import analyze_flows
from generator import generate_tests

def main():
    parser = argparse.ArgumentParser(description="Generate E2E tests for a web application.")
    parser.add_argument("url", help="The base URL of the web application to analyze.")
    parser.add_argument("--depth", type=int, default=2, help="Crawling depth (default: 2).")
    parser.add_argument("--output", default="tests", help="Output directory for generated tests (default: tests).")
    parser.add_argument("--email", help="Email for authentication.")
    parser.add_argument("--password", help="Password for authentication.")
    parser.add_argument("--phone", help="Phone number for authentication.")
    parser.add_argument("--otp", help="OTP code for authentication.")

    args = parser.parse_args()

    try:
        print(f"Starting analysis of {args.url}...")

        # Step 1: Crawl the application
        crawled_data = crawl_application(args.url, depth=args.depth)
        print(f"Crawled {len(crawled_data)} pages.")

        # Step 2: Analyze user flows
        flows = analyze_flows(crawled_data)
        print(f"Identified {len(flows)} user flows.")

        # Step 3: Generate tests
        credentials = {
            'email': args.email,
            'password': args.password,
            'phone': args.phone,
            'otp': args.otp
        }
        generate_tests(flows, output_dir=args.output, credentials=credentials)
        print(f"Generated tests in {args.output}/ directory.")

        print("Test generation complete!")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
