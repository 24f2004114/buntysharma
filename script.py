
# Create the HTML, CSS, and JavaScript files for the manifesto website

# HTML - index.html (Home Page)
html_index = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bunty Sharma - Manifesto</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <div class="container home-container">
        <div class="profile-section">
            <div class="profile-image">
                <img src="profile.jpg" alt="Bunty Sharma">
            </div>
            <h1 class="name">BUNTY SHARMA</h1>
            <p class="position">Candidate for General Secretary, Student Affairs</p>
            
            <div class="button-group">
                <a href="manifesto.html" class="btn btn-primary">
                    <span>📋</span> View Manifesto
                </a>
                <a href="https://instagram.com/your_instagram" target="_blank" class="btn btn-secondary">
                    <span>📷</span> Instagram
                </a>
            </div>
        </div>
        
        <div class="tagline">
            <p>"Making your student affairs my main affair."</p>
        </div>
    </div>
</body>
</html>"""

# HTML - manifesto.html (Manifesto Page)
html_manifesto = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Manifesto - Bunty Sharma</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <div class="manifesto-page">
        <header class="manifesto-header">
            <h1>BUNTY SHARMA</h1>
            <p>Candidate for General Secretary, Student Affairs</p>
            <a href="index.html" class="btn-back">← Back to Home</a>
        </header>

        <div class="container">
            <section class="mission-section">
                <h2>MY MISSION</h2>
                <p>To build a supportive, active, and united campus. I will be the active link between students, clubs, and the administration, ensuring every voice is heard, every problem is addressed, and every event succeeds.</p>
            </section>

            <section class="plans-section">
                <h2>KEY PLANS & INITIATIVES</h2>
                <div class="plans-grid">
                    <div class="plan-card">
                        <h3>🍽️ Better Mess Food</h3>
                        <p>Establish a <strong>student-led Mess Monitoring Committee</strong> to ensure <strong>food quality</strong>, hygiene, and menu <strong>variety</strong>.</p>
                    </div>

                    <div class="plan-card">
                        <h3>🏠 Upgrade Hostel Facilities</h3>
                        <p>Conduct regular audits and ensure timely <strong>maintenance</strong> of Wi-Fi, water purifiers, <strong>laundry services</strong>, and <strong>sanitation</strong>.</p>
                    </div>

                    <div class="plan-card">
                        <h3>📢 Public Grievance Resolution</h3>
                        <p>Launch a public <strong>channel</strong> where <strong>students</strong> can list daily <strong>difficulties</strong> and see them openly <strong>tracked</strong> and <strong>resolved</strong>.</p>
                    </div>

                    <div class="plan-card">
                        <h3>🚌 Bus Facility for Events</h3>
                        <p>Create a <strong>reliable</strong> bus <strong>scheduling system</strong> for students <strong>attending inter-college fests</strong> and city-based <strong>events</strong>.</p>
                    </div>

                    <div class="plan-card">
                        <h3>👨‍🏫 Faculty & TA Support System</h3>
                        <p>Establish a formal <strong>channel</strong> for students to comfortably seek <strong>academic</strong> and <strong>personal guidance</strong> from <strong>faculty</strong> and <strong>seniors</strong>.</p>
                    </div>

                    <div class="plan-card">
                        <h3>🎯 Central Event Resource Pool</h3>
                        <p>Build a <strong>shared</strong> system of <strong>volunteers</strong> and resources (media, design, logistics) to help all clubs <strong>run</strong> their events <strong>smoothly</strong>.</p>
                    </div>

                    <div class="plan-card">
                        <h3>🤝 Inter-Club Collaboration</h3>
                        <p><strong>Actively</strong> encourage and <strong>facilitate</strong> joint events to bring student groups together for <strong>bigger</strong>, more creative <strong>programs</strong>.</p>
                    </div>

                    <div class="plan-card">
                        <h3>🔗 Transparent Admin Link</h3>
                        <p>Serve as a <strong>reliable bridge</strong> to the <strong>administration</strong>, <strong>ensuring</strong> student <strong>concerns</strong> are raised and <strong>resolved</strong> efficiently.</p>
                    </div>

                    <div class="plan-card">
                        <h3>💰 Advance Funding for Clubs</h3>
                        <p>End the <strong>reimbursement</strong> system; secure <strong>advance payments</strong> for all <strong>club</strong> events to <strong>remove</strong> the financial <strong>burden</strong> from students.</p>
                    </div>

                    <div class="plan-card">
                        <h3>📅 Centralized Event Calendar</h3>
                        <p>Create a transparent, <strong>shared</strong> booking <strong>system</strong> for all <strong>clubs</strong> to <strong>deconflict</strong> event <strong>dates</strong>, avoid clashes, and <strong>reserve venues</strong> in advance.</p>
                    </div>
                </div>
            </section>

            <section class="experience-section">
                <h2>CONTRIBUTIONS & EXPERIENCE</h2>
                <div class="experience-grid">
                    <div class="experience-card">
                        <h3>Led & Organized Diverse Events</h3>
                        <p>Conceptualized and launched <strong>'Laggedout 1.0'</strong> (E-sports), <strong>managed tournaments</strong> like <strong>'Mind Masters Open'</strong> and badminton, and successfully <strong>led</strong> the <strong>Inter-IIIT carrom trials</strong>.</p>
                    </div>

                    <div class="experience-card">
                        <h3>Secured External Support</h3>
                        <p>(PR Lead, FOSS Club): Successfully <strong>brought in sponsors</strong>, <strong>community partners</strong>, and guest <strong>speakers</strong>, building a <strong>strong external network</strong> that can <strong>benefit</strong> all college <strong>clubs</strong>.</p>
                    </div>

                    <div class="experience-card">
                        <h3>Campus-Wide Collaboration</h3>
                        <p>Actively <strong>supported other</strong> student <strong>activities</strong>, <strong>including</strong> assisting with the official <strong>athletics</strong> trials and volunteering for <strong>on-ground</strong> management at <strong>'Aarambh 4.0'</strong>.</p>
                    </div>

                    <div class="experience-card">
                        <h3>Problem Solver</h3>
                        <p>Known as an <strong>approachable</strong> and effective <strong>problem-solver</strong> for event <strong>logistics</strong> and <strong>administrative approvals</strong>.</p>
                    </div>
                </div>
            </section>

            <section class="contact-section">
                <h2>CONTACT</h2>
                <div class="contact-info">
                    <p>📱 +91 91167 50096</p>
                    <p>📧 buntyjpr001@gmail.com</p>
                </div>
            </section>

            <div class="footer-tagline">
                <p><strong>"Making your student affairs my main affair."</strong></p>
            </div>
        </div>
    </div>
</body>
</html>"""

# Save HTML files
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_index)

with open('manifesto.html', 'w', encoding='utf-8') as f:
    f.write(html_manifesto)

print("HTML files created successfully!")
