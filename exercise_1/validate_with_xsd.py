from lxml import etree
from pathlib import Path

# Path to data folder
data_dir = Path.cwd() / "data"

# List of (xml, xsd) pairs
files_to_validate = [
    ("book.xml", "book.xsd"),
    ("person.xml", "person.xsd"),
    ("product.xml", "product.xsd"),
    ("settings.xml", "settings.xsd"),
    ("username.xml", "username.xsd"),
    ("example.xml", "example.xsd"),
    ("healthcare.xml", "healthcare.xsd"),
]

# Loop through each pair
for xml_file, xsd_file in files_to_validate:
    print(f"\nChecking {xml_file} against {xsd_file}...")

    try:
        # Load XSD
        with open(data_dir / xsd_file) as xsd:
            schema_doc = etree.parse(xsd)
            schema = etree.XMLSchema(schema_doc)

        # Load XML
        xml_doc = etree.parse(data_dir / xml_file)

        # Validate
        if schema.validate(xml_doc):
            print(f"✅ {xml_file} is valid.")
        else:
            print(f"❌ {xml_file} is invalid:")
            for error in schema.error_log:
                print(f"   - {error.message}")

    except Exception as e:
        print(f"⚠️ Error processing {xml_file}: {e}")