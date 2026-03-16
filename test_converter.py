# test_converter.py
import markdown
from weasyprint import HTML

def test_conversion():
    # Simple markdown content
    md_content = "# Test\n\nThis is a test."
    
    # Convert to HTML
    html = markdown.markdown(md_content)
    
    # Try to generate PDF
    try:
        HTML(string=f"<body>{html}</body>").write_pdf("test.pdf")
        print("✓ PDF generation successful!")
        return True
    except Exception as e:
        print(f"✗ PDF generation failed: {e}")
        return False

if __name__ == "__main__":
    test_conversion()
