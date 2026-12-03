# digest

Compute and verify cryptographic file checksums. Prints the SHA-256 digest of each file by default, or checks a file against a digest you already have. One tool for every algorithm instead of one command per algorithm. Pure Python, stdlib only.

Version: 0.1.0

## Install

```bash
pget install digest
```

## Usage

```bash
digest setup.iso                 # SHA-256 of a file
digest -a sha512 a.zip b.zip     # SHA-512 of two files
digest -a md5 legacy.bin         # MD5, for old checksum lists
digest -c 9f86d0... setup.iso    # Verify a download
echo -n test | digest            # Digest of a pipe
```

## Options

```
-h, --help        Show help message
-v, --version     Show version information
-a ALGORITHM      Hash algorithm (default: sha256)
-c EXPECTED       Check one file against this hex digest
```

## Output

One line per file: hex digest, two spaces, file name. With -c it prints OK or MISMATCH. Exit code 0 on success, 1 on a mismatch, 2 on errors.

## Notes

- Algorithms: md5, sha1, sha224, sha256, sha384, sha512, sha3_256, sha3_512, blake2b, blake2s.
- md5 and sha1 are broken for security; use them only to match old lists.
- Use - as the file name to read standard input.
- Born from purl: after the download comes the verification.

## Tests

```bash
python -m unittest discover -s test -v
```
