from flask import Flask, render_template, request, jsonify, send_file
import mysql.connector

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter

app = Flask(__name__)

# DATABASE CONNECTION

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Adithya@0173",
    database="traffic_db"
)

# HOME PAGE

@app.route('/')
def home():

    return render_template('index.html')

# ADMIN PAGE

@app.route('/admin')
def admin():

    return render_template('admin.html')

# REPORT PAGE

@app.route('/report')
def report():

    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM fines ORDER BY date DESC"
    )

    fines = cursor.fetchall()

    cursor.close()

    return render_template(
        'report.html',
        fines=fines
    )

# CHECK FINE

@app.route('/check_fine', methods=['POST'])
def check_fine():

    data = request.json

    vehicle_no = data.get('vehicle_no')

    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM fines WHERE vehicle_no=%s",
        (vehicle_no,)
    )

    result = cursor.fetchall()

    cursor.close()

    return jsonify(result)

# ADD FINE

@app.route('/add_fine', methods=['POST'])
def add_fine():

    data = request.json

    cursor = db.cursor()

    cursor.execute("""

        INSERT INTO fines
        (
            vehicle_no,
            owner_name,
            violation,
            fine_amount,
            date
        )

        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            NOW()
        )

    """, (

        data['vehicle_no'],
        data['owner_name'],
        data['violation'],
        data['fine_amount']

    ))

    db.commit()

    cursor.close()

    return jsonify({

        "message":
        "✅ Fine Submitted Successfully"

    })

# FINE DETAILS PAGE

@app.route('/fine_details/<vehicle_no>')
def fine_details(vehicle_no):

    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM fines WHERE vehicle_no=%s",
        (vehicle_no,)
    )

    fine = cursor.fetchone()

    cursor.close()

    return render_template(
        'fine_details.html',
        fine=fine
    )

# PDF DOWNLOAD

@app.route('/download_pdf/<vehicle_no>')
def download_pdf(vehicle_no):

    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM fines WHERE vehicle_no=%s",
        (vehicle_no,)
    )

    fine = cursor.fetchone()

    cursor.close()

    pdf_file = f"{vehicle_no}_report.pdf"

    doc = SimpleDocTemplate(

        pdf_file,

        pagesize=letter,

        rightMargin=50,
        leftMargin=50,

        topMargin=60,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    elements = []

    # TITLE

    title = Paragraph(

        """

        <para align=center>

        <font size=26 color='#003366'>

        <b>TRAFFIC FINE REPORT</b>

        </font>

        </para>

        """,

        styles['Title']
    )

    elements.append(title)

    elements.append(Spacer(1, 50))

    # DETAILS

    details = f"""

    <font size=16>

    <b>Owner Name:</b>
    {fine['owner_name']}

    <br/><br/><br/>

    <b>Vehicle Number:</b>
    {fine['vehicle_no']}

    <br/><br/><br/>

    <b>Violation:</b>
    {fine['violation']}

    <br/><br/><br/>

    <b>Fine Amount:</b>
    Rs. {fine['fine_amount']}

    <br/><br/><br/>

    <b>Date:</b>
    {fine['date']}

    </font>

    """

    elements.append(
        Paragraph(details, styles['BodyText'])
    )

    elements.append(Spacer(1, 250))

    # FOOTER

    footer = Paragraph(

        """

        <para align=center>

        <font size=12 color='grey'>

        © Official Government Traffic Record

        </font>

        </para>

        """,

        styles['Italic']
    )

    elements.append(footer)

    # WATERMARK

    def watermark(canvas, doc):

        canvas.saveState()

        canvas.setFont(
            "Helvetica-Bold",
            55
        )

        canvas.setFillGray(0.90)

        canvas.rotate(35)

        canvas.drawCentredString(
            450,
            80,
            "GOVERNMENT COPY"
        )

        canvas.restoreState()

    doc.build(
        elements,
        onFirstPage=watermark
    )

    return send_file(
        pdf_file,
        as_attachment=True
    )

# RUN SERVER

if __name__ == '__main__':

    app.run(debug=True)