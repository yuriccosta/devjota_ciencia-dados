#!/usr/bin/env python3
"""
E2E Test Runner for ciencia-de-dados project.
Supports filtering by Tier (--tier 1, --tier 2, etc.) or Requirement (--req R1, --req R2, etc.).
Produces clean CLI summary reports and returns exit code 0 on full pass.
"""

import argparse
import os
import sys
import time
from pathlib import Path

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

# Ensure venv packages are available if running outside venv
VENV_LIB = Path("/tmp/cd_venv/lib/python3.14/site-packages")
if VENV_LIB.exists() and str(VENV_LIB) not in sys.path:
    sys.path.insert(0, str(VENV_LIB))

import pytest


class TestResultCollector:
    """Pytest plugin to collect test execution metrics per tier and requirement."""
    def __init__(self):
        self.results = []
        self.start_time = None
        self.end_time = None

    def pytest_sessionstart(self, session):
        self.start_time = time.time()

    def pytest_sessionfinish(self, session, exitstatus):
        self.end_time = time.time()

    def pytest_runtest_logreport(self, report):
        if report.when == "call" or (report.when == "setup" and report.skipped):
            node_parts = report.nodeid.split("::")
            file_part = node_parts[0]
            test_name = node_parts[-1]

            tier = "Unknown"
            if "tier1" in file_part:
                tier = "Tier 1"
            elif "tier2" in file_part:
                tier = "Tier 2"
            elif "tier3" in file_part:
                tier = "Tier 3"
            elif "tier4" in file_part:
                tier = "Tier 4"

            req = "-"
            for r in ["r1", "r2", "r3", "r4"]:
                if r in file_part.lower() or r in test_name.lower():
                    req = r.upper()
                    break

            outcome = report.outcome.upper()
            duration = report.duration
            err_msg = ""
            if report.failed:
                err_msg = str(report.longrepr)

            self.results.append({
                "tier": tier,
                "req": req,
                "name": test_name,
                "outcome": outcome,
                "duration": duration,
                "error": err_msg,
            })


def print_banner():
    print("=" * 80)
    print("  CIÊNCIA DE DADOS — COMPREHENSIVE E2E TEST SUITE RUNNER")
    print("=" * 80)


def print_summary_table(results, total_duration, verbose=False):
    print("\n" + "-" * 80)
    print(f"{'Tier':<8} | {'Req':<4} | {'Status':<7} | {'Duration':<8} | {'Test Name'}")
    print("-" * 80)

    tier_stats = {}
    total_passed = 0
    total_failed = 0
    total_skipped = 0

    for r in results:
        tier = r["tier"]
        tier_stats.setdefault(tier, {"pass": 0, "fail": 0, "skip": 0})

        status_str = r["outcome"]
        if status_str == "PASSED":
            status_colored = "\033[92mPASS\033[0m"
            total_passed += 1
            tier_stats[tier]["pass"] += 1
        elif status_str == "FAILED":
            status_colored = "\033[91mFAIL\033[0m"
            total_failed += 1
            tier_stats[tier]["fail"] += 1
        else:
            status_colored = "\033[93mSKIP\033[0m"
            total_skipped += 1
            tier_stats[tier]["skip"] += 1

        dur_str = f"{r['duration']:.2f}s"
        name_str = r["name"]
        if len(name_str) > 45 and not verbose:
            name_str = name_str[:42] + "..."

        print(f"{tier:<8} | {r['req']:<4} | {status_colored:<16} | {dur_str:<8} | {name_str}")

    print("-" * 80)
    print("SUMMARY BY TIER:")
    for tier in sorted(tier_stats.keys()):
        stats = tier_stats[tier]
        t_total = stats["pass"] + stats["fail"] + stats["skip"]
        print(f"  {tier:<8}: {stats['pass']}/{t_total} passed ({stats['fail']} failed, {stats['skip']} skipped)")

    print("-" * 80)
    total_tests = len(results)
    print(f"Total Tests Executed : {total_tests}")
    print(f"Passed               : \033[92m{total_passed}\033[0m")
    print(f"Failed               : \033[91m{total_failed}\033[0m")
    print(f"Skipped              : \033[93m{total_skipped}\033[0m")
    print(f"Total Execution Time : {total_duration:.2f}s")
    print("=" * 80)

    if total_failed > 0:
        print("\nFAILURES DETAIL:")
        for r in results:
            if r["outcome"] == "FAILED":
                print(f"\n[FAIL] {r['tier']} -> {r['name']}:")
                # print summary of error
                lines = r["error"].strip().splitlines()
                summary_lines = lines[-5:] if len(lines) > 5 else lines
                for l in summary_lines:
                    print(f"  {l}")
        print("\n" + "=" * 80)


def main():
    parser = argparse.ArgumentParser(description="Run E2E Test Suite for ciencia-de-dados")
    parser.add_argument("--tier", choices=["1", "2", "3", "4"], help="Filter by test tier (1-4)")
    parser.add_argument("--req", choices=["R1", "R2", "R3", "R4", "r1", "r2", "r3", "r4"], help="Filter by requirement (R1-R4)")
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose pytest output")
    parser.add_argument("-k", "--keyword", help="Filter tests by keyword expression")
    args = parser.parse_args()

    print_banner()

    tests_dir = PROJECT_ROOT / "tests"
    pytest_args = ["-q", "--disable-warnings"]

    if args.tier:
        tier_subdirs = {
            "1": "tier1_feature_coverage",
            "2": "tier2_boundary_corner",
            "3": "tier3_cross_feature",
            "4": "tier4_real_world_workloads",
        }
        target_dir = tests_dir / tier_subdirs[args.tier]
        if args.req:
            req_pattern = f"*{args.req.lower()}*.py"
            matching_files = list(target_dir.glob(req_pattern))
            if matching_files:
                pytest_args.extend([str(f) for f in matching_files])
            else:
                pytest_args.extend(["-k", f"test_{args.req.lower()}"])
                pytest_args.append(str(target_dir))
        else:
            pytest_args.append(str(target_dir))
    elif args.req:
        req_pattern = f"*{args.req.lower()}*.py"
        matching_files = list(tests_dir.rglob(req_pattern))
        if matching_files:
            pytest_args.extend([str(f) for f in matching_files])
        else:
            pytest_args.extend(["-k", f"test_{args.req.lower()}"])
            pytest_args.append(str(tests_dir))
    else:
        pytest_args.append(str(tests_dir))

    if args.keyword:
        pytest_args.extend(["-k", args.keyword])

    collector = TestResultCollector()
    exit_code = pytest.main(pytest_args, plugins=[collector])

    total_duration = 0.0
    if collector.start_time and collector.end_time:
        total_duration = collector.end_time - collector.start_time

    print_summary_table(collector.results, total_duration, verbose=args.verbose)

    # Return 0 if all tests passed, 1 otherwise
    return 0 if exit_code == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
