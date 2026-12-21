# Client-supplied details. Replace None with verified details before public launch.
CONTACT = {
    "address": None,
    "phone": None,
    "cell": None,
    "email": None,
}
SERVICES = [
    {
        "id": "consultations",
        "name": "Consultations",
        "image": "hero.webp",
        "alt": "Illustration of a doctor talking with a patient",
        "summary": "General check-ups, illness and follow-up visits.",
        "detail": "See a doctor to discuss a health concern, have a general check-up or follow up on a previous visit."
    },
    {
        "id": "baby-clinic",
        "name": "Baby clinic and vaccinations",
        "image": "baby.webp",
        "alt": "Illustration of a mother, baby and nurse",
        "summary": "Baby check-ups and vaccinations for your little one.",
        "detail": "The baby clinic provides check-ups and vaccinations. Contact reception to ask about appointment availability and which vaccination records to bring."
    },
    {
        "id": "well-women",
        "name": "Well women checks",
        "image": "women.webp",
        "alt": "Illustration of a woman talking with a clinician",
        "summary": "Routine check-ups and screening for women's health.",
        "detail": "A visit to discuss women's health, routine check-ups and screening. Ask the centre which checks are available and what to expect."
    },
    {
        "id": "minor-procedures",
        "name": "Minor procedures",
        "image": "procedures.webp",
        "alt": "Medical instruments on a clean tray",
        "summary": "Suturing, mole excision and treatment of abscesses.",
        "detail": "The centre offers minor procedures, including stitches (suturing), removal of moles and treatment of abscesses. Contact the centre to arrange an assessment and confirm the procedure."
    },
    {
        "id": "skin-checks",
        "name": "Skin checks",
        "image": "skin.webp",
        "alt": "Illustration of a clinician examining skin",
        "summary": "Assessment of moles and other skin changes.",
        "detail": "A doctor can assess moles or other changes to your skin. Enquire about a skin-check appointment and any follow-up that may be needed."
    },
    {
        "id": "iv-drips",
        "name": "IV vitamin drips",
        "image": "iv.webp",
        "alt": "An IV infusion bag",
        "summary": "Intravenous vitamin infusions, provided on site.",
        "detail": "The centre offers IV vitamin drips. Ask the medical team about eligibility, suitability, available options and costs before arranging treatment."
    },
    {
        "id": "metabolic-clinic",
        "name": "Metabolic clinic",
        "image": "metabolic.webp",
        "alt": "Illustration of a patient discussing health with a clinician",
        "summary": "Support for metabolic health, including blood sugar and weight.",
        "detail": "The metabolic clinic provides support for metabolic health. Contact the centre to learn more about the appointments and assessments available."
    },
    {
        "id": "pbm",
        "name": "PBM (red light) therapy",
        "image": "pbm.webp",
        "alt": "Illustration of a red light therapy device",
        "summary": "Photobiomodulation using red light.",
        "detail": "This service is planned but not yet available. More information about the treatment and launch date will be added when confirmed.",
        "soon": True
    },
]
ONSITE = [
    {
        "id": "ecg",
        "name": "ECG (heart tracing)",
        "image": "ecg.webp",
        "alt": "ECG machine and electrodes",
        "summary": "A test that records the heart's electrical signals, including rate and rhythm.",
        "detail": "ECG stands for electrocardiogram. Ask the centre about appointment arrangements and whether any preparation is required.",
        "reference": "https://www.nhs.uk/tests-and-treatments/electrocardiogram/"
    },
    {
        "id": "lung-function",
        "name": "Lung function testing",
        "image": "lung.webp",
        "alt": "Lung function testing equipment",
        "summary": "Tests to assess how the lungs work.",
        "detail": "Contact the centre to confirm the type of test offered, how to arrange it and what preparation is needed."
    },
    {
        "id": "dispensary",
        "name": "On-site dispensary",
        "image": "dispensary.webp",
        "alt": "Illustrative dispensary shelves",
        "summary": "A dispensary located at the medical centre.",
        "detail": "Ask the reception or dispensary team about medication availability, prescription arrangements and collection."
    },
]
PROVIDERS = [
    {
        "name": "Physiotherapy",
        "image": "physio.webp",
        "alt": "Illustration of physiotherapy in a treatment room",
        "summary": "Support with movement and physical rehabilitation.",
        "contact": None,
        "website": None
    },
    {
        "name": "Laboratory",
        "image": "lab.webp",
        "alt": "Laboratory technician with samples",
        "summary": "Laboratory testing services.",
        "contact": None,
        "website": None
    },
    {
        "name": "X-ray",
        "image": "xray.webp",
        "alt": "X-ray equipment in an examination room",
        "summary": "Diagnostic X-ray imaging.",
        "contact": None,
        "website": None
    },
    {
        "name": "Dietitian",
        "image": "metabolic.webp",
        "alt": "Illustration of a health consultation",
        "summary": "Nutrition advice and support.",
        "contact": None,
        "website": None
    },
]
# Example profiles only. Actual staff counts, identities, credentials and portraits are not yet supplied.
TEAM = [
    {
        "title": "Doctors",
        "description": "Medical consultations, assessment and ongoing care.",
        "members": [
            {
                "name": "Dr. Maya Patel",
                "role": "Doctor",
                "photo": "staff-doctor-1.webp",
                "bio": "Example biography: general consultations, preventative care and follow-up appointments.",
                "details": "Qualifications and professional registration: to be confirmed."
            },
            {
                "name": "Dr. Daniel Morgan",
                "role": "Doctor",
                "photo": "staff-doctor-2.webp",
                "bio": "Example biography: medical assessment and ongoing care for patients and families.",
                "details": "Qualifications and professional registration: to be confirmed."
            },
            {
                "name": "Dr. Lindi Ndlovu",
                "role": "Doctor",
                "photo": "staff-doctor-3.webp",
                "bio": "Example biography: general medical consultations and routine health checks.",
                "details": "Qualifications and professional registration: to be confirmed."
            },
        ]
    },
    {
        "title": "Practice manager",
        "description": "The day-to-day running and coordination of the practice.",
        "members": [
            {
                "name": "Sarah Bennett",
                "role": "Practice manager",
                "photo": "staff-manager.webp",
                "bio": "Example biography: coordinates practice operations and supports the staff team.",
                "details": "Experience and background: to be confirmed."
            },
        ]
    },
    {
        "title": "Nursing staff",
        "description": "Nursing care and support for clinical visits.",
        "members": [
            {
                "name": "Thandi Dlamini",
                "role": "Nursing staff",
                "photo": "staff-nurse-1.webp",
                "bio": "Example biography: supports clinical appointments, routine checks and patient care.",
                "details": "Qualifications and registration: to be confirmed."
            },
            {
                "name": "Arun Pillay",
                "role": "Nursing staff",
                "photo": "staff-nurse-2.webp",
                "bio": "Example biography: assists with nursing care and the day-to-day clinical service.",
                "details": "Qualifications and registration: to be confirmed."
            },
        ]
    },
    {
        "title": "Reception",
        "description": "Appointment enquiries and help navigating the medical centre.",
        "members": [
            {
                "name": "Jamie Adams",
                "role": "Reception",
                "photo": "staff-reception-1.webp",
                "bio": "Example biography: helps patients with appointments, enquiries and practical information.",
                "details": "Team profile: to be confirmed."
            },
            {
                "name": "Nandi Jacobs",
                "role": "Reception",
                "photo": "staff-reception-2.webp",
                "bio": "Example biography: welcomes visitors and helps direct enquiries to the appropriate team.",
                "details": "Team profile: to be confirmed."
            },
        ]
    },
    {
        "title": "Dispensary staff",
        "description": "Assistance with enquiries about medication and the dispensary.",
        "members": [
            {
                "name": "Nisha Reddy",
                "role": "Dispensary staff",
                "photo": "staff-dispensary.webp",
                "bio": "Example biography: assists with dispensary enquiries and collection arrangements.",
                "details": "Qualifications and background: to be confirmed."
            },
        ]
    },
]
