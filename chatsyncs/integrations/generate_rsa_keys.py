#!/usr/bin/env python3
"""
Generate 2048-bit RSA Keypair for Meta WhatsApp Flows & Cloudflare Worker
Author: Nate Herk / Antigravity Flow Engineering Standards
"""
import os
import subprocess
import sys

def generate_keys():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(base_dir, "keys")
    os.makedirs(out_dir, exist_ok=True)
    priv_path = os.path.join(out_dir, "private_key.pem")
    pub_path = os.path.join(out_dir, "public_key.pem")

    try:
        from cryptography.hazmat.primitives.asymmetric import rsa
        from cryptography.hazmat.primitives import serialization

        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )

        # Private Key (PKCS#8 PEM)
        priv_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )

        # Public Key (SubjectPublicKeyInfo PEM)
        pub_pem = private_key.public_key().public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

        with open(priv_path, "wb") as f:
            f.write(priv_pem)
        with open(pub_path, "wb") as f:
            f.write(pub_pem)

        print(f"SUCCESS: Generated 2048-bit RSA Keypair:")
        print(f"  • Private Key: {priv_path}")
        print(f"  • Public Key:  {pub_path}")
        return True
    except ImportError:
        # Fallback to OpenSSL CLI if cryptography module is not installed
        try:
            subprocess.run(["openssl", "genrsa", "-out", priv_path, "2048"], check=True)
            subprocess.run(["openssl", "rsa", "-in", priv_path, "-pubout", "-out", pub_path], check=True)
            print(f"SUCCESS (via OpenSSL): Generated 2048-bit RSA Keypair.")
            return True
        except Exception as e:
            print(f"Could not generate keys automatically: {e}")
            print("Run: pip install cryptography, then re-run this script.")
            return False

if __name__ == "__main__":
    generate_keys()

