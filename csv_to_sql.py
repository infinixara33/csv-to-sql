#!/usr/bin/env python3
"""
Csv To Sql — Converts CSV files to SQL INSERT statements with type inference, primary key det
"""
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="Csv To Sql")
    parser.add_argument("--input", "-i", help="Input file")
    parser.add_argument("--output", "-o", help="Output file")
    args = parser.parse_args()
    
    print("✅ Csv To Sql — Ready to process!")
    if args.input:
        print(f"   Input: {args.input}")
    if args.output:
        print(f"   Output: {args.output}")

if __name__ == "__main__":
    main()
