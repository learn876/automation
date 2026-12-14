// Generate 2048-bit RSA Keypair using built-in Node.js crypto (zero external dependencies)
const crypto = require('crypto');
const fs = require('fs');
const path = require('path');

const { publicKey, privateKey } = crypto.generateKeyPairSync('rsa', {
  modulusLength: 2048,
  publicKeyEncoding: {
    type: 'spki',
    format: 'pem'
  },
  privateKeyEncoding: {
    type: 'pkcs8',
    format: 'pem'
  }
});

const outDir = 'c:\\Users\\SHAIK ATIF\\Voice agent - Text';
const privPath = path.join(outDir, 'private_key.pem');
const pubPath = path.join(outDir, 'public_key.pem');

fs.writeFileSync(privPath, privateKey);
fs.writeFileSync(pubPath, publicKey);

console.log('SUCCESS: Generated 2048-bit RSA Keypair using Node.js WebCrypto:');
console.log('  • Private Key (PKCS#8 PEM):', privPath);
console.log('  • Public Key  (SPKI PEM):  ', pubPath);

