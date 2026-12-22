#!/usr/bin/env python3
"""Validate and clean ecommerce CSV; remove customer names for safer public sharing.
Usage: python clean_data.py input.csv sales_data_clean.csv
"""
import argparse
from pathlib import Path
import pandas as pd

REQUIRED = ['Order ID','Order Date','Region','City','Category','Sub-Category',
            'Product Name','Quantity','Unit Price','Discount','Sales','Profit','Payment Mode']

def clean(input_file, output_file):
    data = pd.read_csv(input_file, encoding='utf-8-sig')
    data.columns = data.columns.str.strip()
    missing = set(REQUIRED).difference(data.columns)
    if missing:
        raise ValueError('Missing columns: '+', '.join(sorted(missing)))
    original_count = len(data)
    for col in data.select_dtypes(include=['object','string']).columns:
        data[col] = data[col].astype('string').str.strip()
        data[col] = data[col].replace('', pd.NA)
    data['Order Date'] = pd.to_datetime(data['Order Date'],errors='coerce')
    for col in ['Order ID','Quantity','Unit Price','Discount','Sales','Profit']:
        data[col] = pd.to_numeric(data[col], errors='coerce')
    data = data.dropna(subset=REQUIRED)
    data = data[(data['Quantity']>0)&(data['Unit Price']>=0)&
                (data['Discount'].between(0,100))&(data['Sales']>=0)]
    data = data.drop_duplicates(subset=['Order ID'],keep='first')
    for col in ['Order ID','Quantity','Unit Price','Discount']:
        if not (data[col] % 1 == 0).all():
            raise ValueError(f'{col} contains decimal values; review your source')
        data[col] = data[col].astype('int64')
    data['Order Date'] = data['Order Date'].dt.strftime('%Y-%m-%d')
    # Customer Name is deliberately excluded from the public dataset.
    data = data[REQUIRED]
    data = data.sort_values(['Order Date','Order ID'])
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(output_file,index=False)
    print(f'Input rows: {original_count}; output rows: {len(data)}; removed: {original_count-len(data)}')
    print(f'Output: {output_file}')
    return data

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',help='Original ecommerce sales CSV')
    parser.add_argument('output',nargs='?',default='sales_data_clean.csv')
    args=parser.parse_args()
    clean(args.input,args.output)
