"""All website text in English (the source). Translations live in i18n/<lang>.json with the same keys.
Facts only from the owner, the old site and UniEra's own public Instagram posts."""

LANGS = [("en", "English"), ("ru", "Русский"), ("ko", "한국어"), ("vi", "Tiếng Việt"), ("tr", "Türkçe"), ("az", "Azərbaycanca"),
         ("zh", "中文"), ("ar", "العربية"), ("he", "עברית")]
RTL = {"ar", "he"}

EN = {
    # navigation and shared
    "nav_home": "Home", "nav_results": "Results", "nav_services": "Services", "nav_about": "About",
    "nav_contact": "Contact", "nav_cta": "Talk to us",
    "foot_blurb": "College admissions and career consulting for students in the US and around the world.",
    "foot_contact": "Contact", "foot_office": "Headquarters", "foot_hq": "Chicago, Illinois, USA",
    "foot_remote": "We work with students everywhere, remotely.",
    "foot_fine": "No consultant can guarantee admission, scholarships or visas. Results depend on each student.",
    "foot_privacy": "Privacy policy", "lang_label": "Language",
    "see_post": "See the post", "accepted": "Accepted",

    # home: hero
    "hero_kicker": "College admissions, without borders",
    "hero_h1_a": "Your path to", "hero_h1_b": "starts here.",
    "hero_rotate": "Harvard|Stanford|Columbia|Cornell|UC Berkeley|UChicago|Oxford|Hong Kong",
    "hero_lead": "UniEra is a boutique, AI-powered admissions consultancy. Our mentors are current and former professionals at Meta, Deloitte, EY and leading AI labs who want to help the next generation get in, from the US and from anywhere in the world.",
    "hero_cta1": "Book a free first call", "hero_cta2": "See our results",
    "live_title": "Latest acceptances", "live_badge": "Live",
    "lang_note": "Support in English, Russian, Korean, Vietnamese, Turkish, Azerbaijani, Chinese, Arabic and Hebrew",

    # home: logos
    "logos_title": "Our mentors have worked at",
    "logos_note": "and at leading AI labs. Company names are shown to describe our mentors' experience; UniEra isn't affiliated with these companies.",

    # home: numbers
    "num1": "740", "num1_pre": "$", "num1_suf": "K", "num1_label": "in scholarships for one student, Giorgi (2025)",
    "num2": "100", "num2_pre": "$", "num2_suf": "K", "num2_label": "President's Scholarship for Ramiz at the University of Miami",
    "num3": "9", "num3_pre": "", "num3_suf": "", "num3_label": "languages we support you in",
    "num4": "50", "num4_pre": "", "num4_suf": "", "num4_label": "countries highlighted on our map, and we help students anywhere, remotely",

    # home: acceptances
    "acc_kicker": "Recent acceptances",
    "acc_h2": "Harvard. Cornell. Columbia. Stanford. And counting.",
    "acc_all": "All results",

    # home: map
    "map_kicker": "Global, remote, personal",
    "map_h2": "Wherever you are, we're already there.",
    "map_lead": "Our headquarters is in Chicago, and our team works with students across the US, Europe, Central Asia, the Middle East, Asia, Africa and Latin America. Everything happens online, in your language and your time zone.",
    "map_hint": "Highlighted: countries our students come from. Lines: their journeys to universities abroad.",

    # home: US students
    "us_kicker": "Applying from the US?",
    "us_h2": "American students, this is for you too.",
    "us_lead": "We help US high school students build a smart college list and an application that sounds like them.",
    "us_1": "Balanced college lists: reach, target and likely schools",
    "us_2": "Common App and supplemental essays: your words, our honest feedback",
    "us_3": "SAT and ACT planning, and test-optional strategy",
    "us_4": "Early Decision and Early Action timing",
    "us_5": "Financial aid and merit scholarship applications",
    "us_6": "Career conversations with professionals in the field you want",

    # home: how it works
    "how_kicker": "How it works", "how_h2": "Six steps. One team with you the whole way.",
    "step": "Step", "of": "of",
    "s1_t": "First conversation", "s1_d": "We learn your goals, grades, interests and budget, and tell you honestly where you stand.",
    "s2_t": "Your plan and checklist", "s2_d": "Transcripts, tests, recommenders and deadlines, organised in one plan we keep on track.",
    "s3_t": "Country, university and major", "s3_d": "A tailored list matched to your profile, career goals and finances.",
    "s4_t": "Talk to people in the field", "s4_d": "Conversations with mentors already working where you want to go.",
    "s5_t": "Essays, aid and submission", "s5_d": "Feedback on your essays, scholarship and financial aid applications, and a final check of everything.",
    "s6_t": "Decisions and next steps", "s6_d": "We help you compare offers, choose, and get ready to go.",

    # home: services
    "svc_kicker": "What we do", "svc_h2": "Services",
    "svc_lead": "Everything you need to get in, in one team, plus career coaching from our mentors.",
    "svc1_t": "Portfolio building", "svc1_d": "Find the activities, volunteer programs and projects that show who you really are.",
    "svc1_b1": "Extracurricular and activity planning", "svc1_b2": "Volunteer and community programs", "svc1_b3": "Summer programs, competitions and projects",
    "svc2_t": "Research and publications", "svc2_d": "Find research opportunities with faculty and programs at top universities, including the Ivy League.",
    "svc2_b1": "Matching you with research programs and mentors", "svc2_b2": "Outreach to professors and labs at top universities", "svc2_b3": "Help preparing papers for journals and competitions (each journal decides what it publishes)",
    "svc3_t": "Strategic university choices", "svc3_d": "A smart, balanced list of countries, universities and majors matched to your profile, goals and budget.",
    "svc3_b1": "Reach, target and likely schools", "svc3_b2": "Country and major strategy", "svc3_b3": "Early Decision and Early Action timing",
    "svc4_t": "Essay coaching and editing", "svc4_d": "Brainstorming, structure and careful editing. Your story in your own words: we never write it for you.",
    "svc4_b1": "Personal statements and Common App essays", "svc4_b2": "Supplemental and scholarship essays", "svc4_b3": "Rounds of feedback and editing",
    "svc5_t": "End-to-end application support", "svc5_d": "From the first checklist to the final submit button, we manage every step with you.",
    "svc5_b1": "Document checklists and deadlines", "svc5_b2": "Recommendation letter guidance", "svc5_b3": "A final check of every application",
    "svc6_t": "Financial aid and scholarships", "svc6_d": "Studying abroad is expensive. We help you find and apply for financial aid and scholarships.",
    "svc6_b1": "Need-based aid applications (CSS Profile, FAFSA)", "svc6_b2": "Merit and external scholarships", "svc6_b3": "Comparing aid offers",
    "svc7_t": "SAT, IELTS, TOEFL, GRE and GMAT support", "svc7_d": "A study plan, practice and test-day strategy for the exams your universities require.",
    "svc7_b1": "Which tests you need, and when", "svc7_b2": "A personal study plan and practice", "svc7_b3": "Score-sending and test-optional strategy",
    "svc8_t": "Career consulting", "svc8_d": "Stand out in the job market with guidance from current and former professionals at Meta, Deloitte, EY and leading AI labs.",
    "svc8_b1": "CV and cover letter feedback", "svc8_b2": "Interview practice", "svc8_b3": "Conversations with industry professionals",
    "learn_more": "Learn more",

    # home: final call
    "cta_h2": "Ready to enter the UniEra?", "cta_lead": "Tell us about yourself. A real person on our team will reply.",
    "cta_btn": "Send us a message",

    # results page
    "res_title": "Results", "res_h1": "Real students. Real acceptances.",
    "res_lead": "A selection of acceptances and scholarships our students earned and that we celebrated on Instagram. Every one is the student's own hard work.",
    "res_class": "Class of",
    "res_fine": "University names are shown for information only. UniEra isn't affiliated with or endorsed by these universities. Past results don't guarantee future admissions.",

    # services page
    "sv_h1": "Support for every step, from your first idea to your first job.",
    "sv_lang_h": "In your language", "sv_lang_p": "We work with you and your family in English, Russian, Korean, Vietnamese, Turkish, Azerbaijani, Chinese, Arabic or Hebrew.",
    "sv_cta_h": "Not sure which service fits?", "sv_cta_p": "Send us a message and we'll suggest the best next step. No pressure.",

    # about page
    "ab_kicker": "About UniEra",
    "ab_h1": "We were the outsiders once. Now we open the doors.",
    "ab_lead": "UniEra's founders were international students who had to figure out top universities and top careers on their own. Today our team works at companies like Meta, Deloitte, EY and leading AI labs. We built UniEra so no ambitious student has to do it alone.",
    "ab_m1": "Ambition", "ab_m2": "is everywhere.", "ab_m3": "Guidance", "ab_m4": "isn't.", "ab_m5": "We're changing that.",
    "ab_story_k": "Our story", "ab_story_h": "Built by people who lived it.",
    "ab_story_p1": "UniEra started in Chicago, Illinois, formed by bringing several study abroad agencies together. Our team includes young professionals and former students from the United States, Türkiye, Singapore, Azerbaijan, Kazakhstan, the UAE and Kyrgyzstan.",
    "ab_story_p2": "We know how expensive studying abroad can be, so we work with every student to look for strong financial aid and scholarships.",
    "ab_mission_k": "Mission", "ab_mission": "Give every ambitious student, wherever they're from, the best college application experience in the world.",
    "ab_vision_k": "Vision", "ab_vision": "Become the first call for every student who dreams of studying at a top university.",
    "ab_vals_k": "What we stand for", "ab_vals_h": "Our rules. No exceptions.",
    "ab_v1_t": "Honesty first", "ab_v1_d": "We tell you where you really stand, even when it's not what you hoped to hear.",
    "ab_v2_t": "Your application stays yours", "ab_v2_d": "We guide and give feedback. We never write your essays for you.",
    "ab_v3_t": "No false promises", "ab_v3_d": "No one can guarantee admission, scholarships or visas, and we never will.",
    "ab_v4_t": "Personal, always", "ab_v4_d": "Every student gets a plan built around their goals, not a template.",
    "ab_v5_t": "Mentors who've done it", "ab_v5_d": "Advice from people who walked the same path and now work at the companies you admire.",
    "ab_v6_t": "Excellence in every detail", "ab_v6_d": "Deadlines, documents, essays: we care about the small things because they decide outcomes.",
    "ab_team_k": "Who guides you", "ab_team_h": "Current and former professionals at",
    "ab_team_p": "...and at leading AI labs. They mentor because they want the next generation to go further than they did.",

    # contact page
    "ct_h1": "Begin your journey here.",
    "ct_lead": "Tell us a little about yourself. A person on our team reads every message and replies to you personally.",
    "ct_other": "Prefer another way? Email {EMAIL}, call {PHONE}, or message us on Instagram.",
    "f_who": "I am a", "f_choose": "Choose one", "f_student": "Student", "f_parent": "Parent or guardian",
    "f_school": "School or partner organization", "f_job": "Job applicant", "f_other": "Other",
    "f_name": "Full name", "f_email": "Email", "f_phone": "Phone or WhatsApp (optional)", "f_country": "Country",
    "f_interest": "Interested in", "f_i1": "University admissions", "f_i2": "Test prep (SAT, IELTS, TOEFL, GRE, GMAT)", "f_i3": "Career consulting",
    "f_i4": "Partnership", "f_i5": "Working at UniEra", "f_i6": "Something else",
    "f_start": "Planned start year (optional)", "f_lang": "Preferred language", "f_msg": "Your message",
    "f_agree": "I agree that UniEra may use these details to reply to me, as described in the privacy policy. If I'm under 18, a parent or guardian knows I'm writing.",
    "f_nosens": "Please don't send passwords, passport numbers or payment details here.",
    "f_send": "Send message", "f_sending": "Sending...",
    "f_ok": "Thank you! Your message reached our team. We'll reply to you personally soon.",
    "f_err": "Sorry, that didn't send. Please email us at {EMAIL}.",
    "f_missing": "Please fill in your name, email and message, and tick the box.",
}
