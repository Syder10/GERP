from setuptools import setup, find_packages

with open("requirements.txt") as f:
    install_requires = f.read().strip().split("\n")

setup(
    name="gerp",
    version="0.0.1",
    description="Custom ERP application built on Frappe/ERPNext",
    author="GERP Team",
    author_email="admin@gerp.com",
    packages=find_packages(),
    zip_safe=False,
    include_package_data=True,
    install_requires=install_requires,
)
