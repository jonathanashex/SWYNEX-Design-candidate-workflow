#!/usr/bin/env python3
from workflow_rules import audit_dataset
import argparse
p=argparse.ArgumentParser()
p.add_argument('--input',required=True)
p.add_argument('--output',required=True)
a=p.parse_args()
for key,value in audit_dataset(a.input,a.output).items():
    print(f'{key}: {value}')
print('Original input was not modified.')
