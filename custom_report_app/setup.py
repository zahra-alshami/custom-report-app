
from setuptools import setup, find_packages

setup(
    name='custom_report_app',  # Use your actual app name
    version='0.0.1',
    description='Custom PDF formats for core ERPNext reports',
    author='Asdamsoft',
    author_email='info@asdamsoft.com',
    packages=find_packages(),
    zip_safe=False,
    include_package_data=True,
    install_requires=frappe.requirements(),
)
