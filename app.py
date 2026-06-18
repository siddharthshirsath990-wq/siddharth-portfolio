# ========================================================
# Assignment Task - Portfolio Website using Python & Flask
# Created by: Siddharth Sunil Shirsath
# ========================================================

# Flask module se Flask class aur render_template_string ko import kiya hai
# Taaki hum direct Python file se hi HTML ko render (display) kar sakein
from flask import Flask, render_template_string

# Flask app ka ek instance bana rahe hain yahan
app = Flask(__name__)

# Mere portfolio ka saara HTML code is 'html_content' naam ke variable me store kiya hai
# Isme bina kisi CSS ke, sirf basic HTML tags ka use kiya hai
html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Siddharth Shirsath - Portfolio</title>
</head>
<body>

    <header>
        <h1>Siddharth Sunil Shirsath</h1>
        <p>Frontend Web Developer</p>
    </header>

    <section>
        <h2>About Me</h2>
        <p>
            I am a B.Tech Information Technology student at G.H. Raisoni College of Engineering and Management, Pune.
            I have knowledge of HTML, CSS, JavaScript and basic Java programming.
            I am interested in building responsive and user-friendly web applications.
        </p>
    </section>

    <section>
        <h2>Skills</h2>
        <ul>
            <li>HTML</li>
            <li>CSS</li>
            <li>JavaScript</li>
            <li>Java</li>
        </ul>
    </section>

    <section>
        <h2>Interests</h2>
        <ul>
            <li>Web Development</li>
            <li>Learning New Technologies</li>
            <li>Creating Projects</li>
        </ul>
    </section>

    <section>
        <h2>Projects</h2>
        <h3>Hospital Management System</h3>
        <p>A web-based project designed to manage hospital operations, patient details and services efficiently.</p>

        <h3>Personal Portfolio Website</h3>
        <p>A portfolio website created using HTML to showcase my skills, projects and contact details.</p>
    </section>

    <section>
        <h2>Education</h2>
        <p>
            <b>G.H. Raisoni College of Engineering and Management, Pune</b><br>
            B.Tech Information Technology (2024 - 2028)<br>
            CGPA: 8.99/10
        </p>
    </section>

    <section>
        <h2>Contact</h2>
        <p>Email: siddharthshirsath990@gmail.com</p>
        <p>LinkedIn: www.linkedin.com/in/siddharth-shirsath-370ab8359</p>
        <p>Phone: 9970800655</p>
    </section>

</body>
</html>
"""

# Yeh home page ka route (/) set kiya hai
# Jab bhi koi local link open karega, toh yeh home() function call hoga
@app.route('/')
def home():
    # Yeh function upar wali HTML string ko browser me webpage ki tarah dikha dega
    return render_template_string(html_content)

# Yeh main condition check hai code ko run karne ke liye
if __name__ == '__main__':
    # Isse local server start ho jayega (http://127.0.0.1:5000/)
    # debug=True rakha hai taaki real-time changes automatic update ho jayein
    app.run(debug=True)