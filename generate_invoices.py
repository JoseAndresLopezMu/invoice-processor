"""Script para generar facturas PDF de ejemplo realistas con fpdf2."""
from fpdf import FPDF
from pathlib import Path

OUT = Path(__file__).parent / "documents"
OUT.mkdir(exist_ok=True)


def make_invoice(
    filename: str,
    proveedor: str,
    nif: str,
    cliente: str,
    nif_cliente: str,
    numero: str,
    fecha: str,
    vencimiento: str,
    lineas: list[dict],  # [{concepto, cantidad, precio_u}]
    iva_pct: float = 21.0,
):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_margins(20, 20, 20)
    pdf.set_auto_page_break(auto=True, margin=20)

    # ── Header ──────────────────────────────────────────────────────────────
    pdf.set_font("Helvetica", "B", 22)
    pdf.set_text_color(30, 90, 160)
    pdf.cell(0, 12, proveedor, ln=True)

    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 5, f"NIF/CIF: {nif}", ln=True)
    pdf.ln(4)

    # ── Título FACTURA ───────────────────────────────────────────────────────
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(30, 90, 160)
    pdf.cell(0, 10, "FACTURA", ln=True)
    pdf.set_draw_color(30, 90, 160)
    pdf.set_line_width(0.6)
    pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.ln(4)

    # ── Meta info ────────────────────────────────────────────────────────────
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(50, 50, 50)
    col_w = 85

    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(col_w, 6, "DATOS DEL EMISOR", ln=False)
    pdf.cell(col_w, 6, "DATOS DEL CLIENTE", ln=True)

    pdf.set_font("Helvetica", "", 10)
    pdf.cell(col_w, 5, proveedor, ln=False)
    pdf.cell(col_w, 5, cliente, ln=True)
    pdf.cell(col_w, 5, f"NIF: {nif}", ln=False)
    pdf.cell(col_w, 5, f"NIF: {nif_cliente}", ln=True)
    pdf.ln(4)

    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(45, 6, "Nº Factura:", ln=False)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(50, 6, numero, ln=False)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(45, 6, "Fecha emisión:", ln=False)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(30, 6, fecha, ln=True)

    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(45, 6, "Fecha vencimiento:", ln=False)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(50, 6, vencimiento, ln=True)
    pdf.ln(6)

    # ── Tabla de líneas ──────────────────────────────────────────────────────
    pdf.set_fill_color(30, 90, 160)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(95, 8, "CONCEPTO", border=0, fill=True, ln=False, align="L")
    pdf.cell(20, 8, "CANT.", border=0, fill=True, ln=False, align="C")
    pdf.cell(35, 8, "PRECIO UNIT.", border=0, fill=True, ln=False, align="R")
    pdf.cell(20, 8, "IMPORTE", border=0, fill=True, ln=True, align="R")

    pdf.set_text_color(50, 50, 50)
    pdf.set_font("Helvetica", "", 10)
    subtotal = 0.0
    fill = False
    for l in lineas:
        importe = l["cantidad"] * l["precio_u"]
        subtotal += importe
        pdf.set_fill_color(235, 242, 255) if fill else pdf.set_fill_color(255, 255, 255)
        pdf.cell(95, 7, l["concepto"], border=0, fill=True, ln=False)
        pdf.cell(20, 7, str(l["cantidad"]), border=0, fill=True, ln=False, align="C")
        pdf.cell(35, 7, f"{l['precio_u']:.2f} EUR", border=0, fill=True, ln=False, align="R")
        pdf.cell(20, 7, f"{importe:.2f}", border=0, fill=True, ln=True, align="R")
        fill = not fill

    pdf.ln(4)
    pdf.set_draw_color(30, 90, 160)
    pdf.set_line_width(0.3)
    pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.ln(3)

    # ── Totales ──────────────────────────────────────────────────────────────
    iva_importe = round(subtotal * iva_pct / 100, 2)
    total = round(subtotal + iva_importe, 2)

    def total_row(label, value, bold=False):
        pdf.set_font("Helvetica", "B" if bold else "", 10)
        pdf.cell(130, 6, "", ln=False)
        pdf.cell(30, 6, label, ln=False, align="R")
        pdf.cell(10, 6, f"{value:.2f} EUR", ln=True, align="R")

    total_row("Subtotal:", subtotal)
    total_row(f"IVA ({iva_pct:.0f}%):", iva_importe)
    pdf.set_line_width(0.4)
    pdf.line(130, pdf.get_y(), 190, pdf.get_y())
    total_row("TOTAL:", total, bold=True)

    pdf.ln(10)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(130, 130, 130)
    pdf.cell(0, 5, "Gracias por su confianza. Pago por transferencia bancaria en el plazo indicado.", ln=True, align="C")

    pdf.output(str(OUT / filename))
    print(f"  OK {filename}  subtotal={subtotal:.2f}  IVA={iva_importe:.2f}  total={total:.2f}")


if __name__ == "__main__":
    print("Generando facturas de ejemplo...")

    # 1 — Servicios consultoría
    make_invoice(
        "factura_consultoria_2024.pdf",
        proveedor="TechConsult Solutions S.L.",
        nif="B12345678",
        cliente="Empresa Ejemplo S.A.",
        nif_cliente="A87654321",
        numero="FAC-2024-0042",
        fecha="2024-03-15",
        vencimiento="2024-04-15",
        lineas=[
            {"concepto": "Consultoría estratégica TI (20h)", "cantidad": 20, "precio_u": 95.00},
            {"concepto": "Auditoría de sistemas", "cantidad": 1, "precio_u": 350.00},
            {"concepto": "Informe ejecutivo", "cantidad": 1, "precio_u": 200.00},
        ],
    )

    # 2 — Software / licencias
    make_invoice(
        "factura_software_2024.pdf",
        proveedor="CloudSoft España S.L.",
        nif="B98765432",
        cliente="Empresa Ejemplo S.A.",
        nif_cliente="A87654321",
        numero="INV-2024-1187",
        fecha="2024-04-01",
        vencimiento="2024-04-30",
        lineas=[
            {"concepto": "Licencia anual Microsoft 365 Business (10 usuarios)", "cantidad": 10, "precio_u": 149.00},
            {"concepto": "Adobe Creative Cloud (anual)", "cantidad": 2, "precio_u": 699.00},
            {"concepto": "Soporte técnico premium", "cantidad": 1, "precio_u": 250.00},
        ],
        iva_pct=21.0,
    )

    # 3 — Suministros eléctricos
    make_invoice(
        "factura_suministros_2024.pdf",
        proveedor="Iberdrola Clientes S.A.U.",
        nif="A95075578",
        cliente="Empresa Ejemplo S.A.",
        nif_cliente="A87654321",
        numero="FR-2024-789456",
        fecha="2024-04-30",
        vencimiento="2024-05-20",
        lineas=[
            {"concepto": "Energía eléctrica consumida (1.240 kWh)", "cantidad": 1240, "precio_u": 0.18},
            {"concepto": "Potencia contratada (10 kW)", "cantidad": 1, "precio_u": 48.50},
            {"concepto": "Impuesto sobre electricidad (5,11%)", "cantidad": 1, "precio_u": 12.30},
        ],
        iva_pct=10.0,
    )

    # 4 — Transporte / mensajería
    make_invoice(
        "factura_transporte_2024.pdf",
        proveedor="LogiExpress Iberia S.L.",
        nif="B44556677",
        cliente="Empresa Ejemplo S.A.",
        nif_cliente="A87654321",
        numero="LE-2024-003291",
        fecha="2024-05-10",
        vencimiento="2024-06-10",
        lineas=[
            {"concepto": "Envío urgente nacional 24h (8 paquetes)", "cantidad": 8, "precio_u": 12.50},
            {"concepto": "Transporte paletizado Madrid-Barcelona", "cantidad": 2, "precio_u": 185.00},
            {"concepto": "Seguro de transporte", "cantidad": 1, "precio_u": 45.00},
        ],
        iva_pct=21.0,
    )

    # 5 — Material de oficina
    make_invoice(
        "factura_material_2024.pdf",
        proveedor="OfficeMax Distribución S.A.",
        nif="A33221100",
        cliente="Empresa Ejemplo S.A.",
        nif_cliente="A87654321",
        numero="OM-2024-56789",
        fecha="2024-05-20",
        vencimiento="2024-06-20",
        lineas=[
            {"concepto": "Resma papel A4 80g (caja 5 ud)", "cantidad": 10, "precio_u": 28.50},
            {"concepto": "Cartucho tóner HP LaserJet", "cantidad": 4, "precio_u": 64.90},
            {"concepto": "Bolígrafos BIC (caja 50 ud)", "cantidad": 3, "precio_u": 9.80},
            {"concepto": "Archivadores A4 (pack 10 ud)", "cantidad": 2, "precio_u": 18.50},
        ],
        iva_pct=21.0,
    )

    # 6 — Alquiler de equipos
    make_invoice(
        "factura_alquiler_2024.pdf",
        proveedor="TechRent Equipos S.L.",
        nif="B77889900",
        cliente="Empresa Ejemplo S.A.",
        nif_cliente="A87654321",
        numero="TR-2024-00215",
        fecha="2024-06-01",
        vencimiento="2024-07-01",
        lineas=[
            {"concepto": "Alquiler portátil Dell XPS 15 (30 días)", "cantidad": 3, "precio_u": 120.00},
            {"concepto": "Alquiler proyector Full HD (30 días)", "cantidad": 1, "precio_u": 85.00},
            {"concepto": "Seguro y mantenimiento equipos", "cantidad": 1, "precio_u": 75.00},
        ],
        iva_pct=21.0,
    )

    print("\nTodas las facturas generadas en documents/")
