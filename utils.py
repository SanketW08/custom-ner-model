from docx import Document
from docx.document import Document as _Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.oxml.text.paragraph import CT_P
from docx.oxml.table import CT_Tbl
import pdfplumber
from pathlib import Path
from pydantic import BaseModel

class ReadFileContent:
    def __init__(self):
        pass

    def read_content(self,path):
        file_path = Path(path)

        if file_path.suffix.lower() == ".pdf":
            print("This is a PDF file.")
            return self.get_content_from_pdf(path)
        elif file_path.suffix.lower() == ".txt":
            print("This is a text file.")
            return self.get_content_from_text(path)
        elif file_path.suffix.lower() == ".docx":
            print("This is a Word document.")
            return self.get_content_from_doc(path)
        else:
            print("Unknown or unsupported file type.")
            return False 

    def iter_block_items(self,parent):
        if isinstance(parent, _Document):
            parent_elm = parent.element.body
        else:
            parent_elm = parent._tc  # For table cells

        for child in parent_elm.iterchildren():
            if isinstance(child, CT_P):
                yield Paragraph(child, parent)
            elif isinstance(child, CT_Tbl):
                yield Table(child, parent)


    def get_content_from_doc(self,path):
        try:
            doc = Document(path)
            document_text = ''
            for block in self.iter_block_items(doc):
                if isinstance(block, Paragraph) and block.text:
                    document_text += f'{block.text}\n'
                elif isinstance(block, Table) and block.rows:
                    for row in block.rows:
                        row_content = "\t".join(cell.text for cell in row.cells)
                        document_text += f'{row_content}\n' 
            return document_text
        except Exception as e:
            raise 

    def get_content_from_pdf(self,path):
        try:
            pdf_content = ''
            with pdfplumber.open(path) as pdf:
                for i,page in enumerate(pdf.pages):
                    pdf_content += f'{page.extract_text()}\n'
                    tables = page.extract_tables()
                    for table in tables:
                        pdf_content += f'{table} --TABLE--\n'
                        for row in table:
                            pdf_content += f'{row}\n'
            return pdf_content
        except Exception as e:
            raise

    def get_content_from_text(self,path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                text_content = f.read()
                return text_content
        except Exception as e:
            raise

entity_schema = {
    "COMPANY": "The name of a business or organization",
    "PERSON": "The name of an individual person",
    "PRODUCT_NAME": "The official name of a product or internal project",
    "VERSION_NUMBER": "A specific version number or identifier for a product, like 'v2.1' or 'build 543'",
    "API_ENDPOINT": "A URL path that represents a specific function in an API, e.g., '/users/create'",
    "DOCUMENT_ID": "A unique internal identifier for a document, report, or ticket"
}


# class Entities:
#     "Counterparty",
#     "Initial Valuation Date",
#     "Notional",
#     "ISIN",
#     "Underlying",
#     "Maturity",
#     "Valuation Date",
#     "Coupon",
#     "Barrier",
#     "Bid",
#     "Offer",
#     "PaymentFrequency",
#     "Calendar"
#     ]

entities_to_extract = {
    "Counterparty": "The party in the financial transaction.",
    "Initial Valuation Date": "The first date on which the asset is valued.",
    "Notional": "The nominal amount used to calculate payments.",
    "ISIN": "The International Securities Identification Number.",
    "Underlying": "The asset or index on which the financial product is based.",
    "Maturity": "The date on which the contract expires/matures.",
    "Valuation Date": "A date on which the asset's value is officially determined.",
    "Coupon": "The interest rate or periodic payment on a bond or note.",
    "Barrier": "A predefined price level that triggers a payoff change in a product.",
    "Bid": "The price a buyer is willing to pay for.",
    "Offer": "The price a seller is willing to accept.",
    "PaymentFrequency": "How often interest or payments are made.",
    "Calendar": "The market calendar used for determining business days."
}
