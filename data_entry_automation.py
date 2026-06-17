#!/usr/bin/env python3
"""
Data Entry Automation Script
Demonstrates bulk data processing capability
"""

import csv
import re
from typing import List, Dict

def clean_phone(phone: str) -> str:
    """Standardize phone numbers to Indonesian format"""
    if not phone or phone.lower() in ['invalid', 'n/a', '']:
        return 'Not Provided'
    
    # Remove all non-digits
    digits = re.sub(r'\D', '', phone)
    
    # Convert to 62 format
    if digits.startswith('0'):
        digits = '62' + digits[1:]
    elif not digits.startswith('62'):
        digits = '62' + digits
    
    return digits

def clean_email(email: str) -> str:
    """Validate and clean email addresses"""
    if not email or '@' not in email:
        return 'Not Provided'
    return email.lower().strip()

def clean_name(name: str) -> str:
    """Title case names"""
    if not name:
        return 'Not Provided'
    return name.strip().title()

def process_data(input_file: str, output_file: str):
    """Process and clean CSV data"""
    with open(input_file, 'r') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    cleaned = []
    for row in rows:
        cleaned.append({
            'Name': clean_name(row.get('Name', '')),
            'Email': clean_email(row.get('Email', '')),
            'Phone': clean_phone(row.get('Phone', '')),
            'Company': row.get('Company', 'Unknown').strip() or 'Unknown',
            'Status': row.get('Status', '').strip().title() or 'Not Provided'
        })
    
    with open(output_file, 'w', newline='') as f:
        if cleaned:
            writer = csv.DictWriter(f, fieldnames=cleaned[0].keys())
            writer.writeheader()
            writer.writerows(cleaned)
    
    print(f"✓ Processed {len(cleaned)} records")
    print(f"✓ Output saved to {output_file}")

if __name__ == '__main__':
    process_data('messy_data.csv', 'cleaned_data.csv')
