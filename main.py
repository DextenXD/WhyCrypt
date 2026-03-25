import argparse
from reporter import main

parser = argparse.ArgumentParser(description="WhyCrypt - Learn why encryption evolved from breakable to unbreakable")
parser.add_argument("input", help="Type something")
parser.add_argument("--cipher", choices=["Ceasar", "XOR", "AES"], default="aes")
parser.add_argument("--mode", choices=["Encrypt", "Decrypt"], default="encrypt")
args = parser.parse_args()

if __name__ == "__name__":
  main(args.input, args.cipherm, args.mode)