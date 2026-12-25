#!/usr/bin/env python3

import argparse
import csv
import sys

from iec62056_21.client import Iec6205621Client


def write_csv(csvfile, data):
    writer = csv.writer(csvfile)
    writer.writerow(['address', 'value', 'unit'])
    for dataset in data:
        writer.writerow([dataset.address, dataset.value, dataset.unit])


def main(args):
    client = Iec6205621Client.with_serial_transport(
            port=args.device,
            baudrate=args.baudrate,
            timeout=args.timeout)
    client.connect()
    readout = client.standard_readout()
    client.send_break()
    if args.outfile:
        with open(args.outfile, 'w', newline='') as csvfile:
            write_csv(csvfile, readout.data)
    else:
        write_csv(sys.stdout, readout.data)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('device')
    parser.add_argument('-b', '--baudrate', type=int, default=9600)
    parser.add_argument('-t', '--timeout', type=int, default=60)
    parser.add_argument('-o', '--outfile')
    args = parser.parse_args()
    main(args)
