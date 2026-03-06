# visa_eligibility_data.py

visa_eligibility_data = {
    "India": {
        "Tourist Visa": {
            "age": "No specific limit",
            "passport_validity": "6 months",
            "financial_proof": "Sufficient funds",
            "stay_duration": "Up to 180 days"
        },
        "Student Visa": {
            "age": "18+",
            "admission_offer": "Required from recognized institution",
            "financial_proof": "Tuition + living expenses",
            "language_requirement": "English proficiency"
        },
        "Employment Visa": {
            "job_offer": "Required from Indian employer",
            "minimum_salary": "INR 16.25 LPA (approx)",
            "qualification": "Skilled professional",
            "experience": "Relevant work experience"
        },
        "Business Visa": {
            "business_purpose": "Meetings / trade / investments",
            "financial_proof": "Required",
            "stay_duration": "Short-term"
        }
    },

    "United States": {
        "F1 Student Visa": {
            "age": "18+",
            "admission_offer": "SEVP-approved institution",
            "financial_proof": "Tuition + living expenses",
            "language_requirement": "IELTS/TOEFL",
            "intent": "Non-immigrant"
        },
        "H1B Work Visa": {
            "job_offer": "US employer sponsorship",
            "qualification": "Bachelor’s degree or higher",
            "experience": "Relevant field experience",
            "salary": "As per LCA norms"
        },
        "B1/B2 Tourist Visa": {
            "purpose": "Tourism / business",
            "stay_duration": "Up to 6 months",
            "financial_proof": "Required",
            "intent": "Temporary stay"
        }
    },

    "Canada": {
        "Study Permit": {
            "age": "18+",
            "admission_offer": "Designated Learning Institution",
            "financial_proof": "Tuition + CAD 10,000",
            "language_requirement": "IELTS"
        },
        "Work Permit": {
            "job_offer": "LMIA-approved employer",
            "experience": "Relevant skills",
            "qualification": "As per job role"
        },
        "Express Entry (PR)": {
            "age": "18–45",
            "education": "Post-secondary",
            "language_score": "IELTS / CELPIP",
            "work_experience": "1+ year skilled work"
        }
    },

    "United Kingdom": {
        "Student Visa": {
            "age": "16+",
            "CAS": "Confirmation of Acceptance for Studies",
            "financial_proof": "Tuition + living costs",
            "language_requirement": "IELTS"
        },
        "Skilled Worker Visa": {
            "job_offer": "UK sponsor license",
            "salary": "Minimum threshold required",
            "language_requirement": "English"
        }
    },

    "Australia": {
        "Student Visa (Subclass 500)": {
            "age": "18+",
            "COE": "Confirmation of Enrollment",
            "financial_proof": "Tuition + living costs",
            "language_requirement": "IELTS/PTE"
        },
        "Skilled Work Visa": {
            "age": "Under 45",
            "skills_assessment": "Required",
            "experience": "Relevant occupation",
            "points_test": "Minimum points required"
        }
    },

    "Germany": {
        "Student Visa": {
            "admission_offer": "German university",
            "blocked_account": "€11,208",
            "language_requirement": "German / English"
        },
        "EU Blue Card": {
            "job_offer": "Qualified employment",
            "salary": "Minimum threshold",
            "qualification": "Recognized degree"
        }
    },

    "France": {
        "Student Visa": {
            "admission_offer": "Recognized institution",
            "financial_proof": "Living expenses",
            "language_requirement": "French / English"
        }
    },

    "Japan": {
        "Student Visa": {
            "admission_offer": "Japanese institution",
            "financial_proof": "Living + tuition",
            "language_requirement": "Japanese / English"
        },
        "Work Visa": {
            "qualification": "Degree or experience",
            "job_offer": "Japanese employer"
        }
    },

    "South Korea": {
        "D-2 Student Visa": {
            "admission_offer": "Recognized university",
            "financial_proof": "Required",
            "language_requirement": "Korean / English"
        }
    },

    "New Zealand": {
        "Student Visa": {
            "admission_offer": "NZ institution",
            "financial_proof": "Living + tuition",
            "language_requirement": "IELTS"
        }
    },

    "Ireland": {
        "Study Visa": {
            "admission_offer": "Recognized institution",
            "financial_proof": "€7,000+",
            "language_requirement": "IELTS"
        }
    },

    "Singapore": {
        "Employment Pass": {
            "job_offer": "Singapore employer",
            "salary": "Minimum SGD threshold",
            "qualification": "Degree or experience"
        }
    },

    "United Arab Emirates": {
        "Employment Visa": {
            "job_offer": "UAE employer",
            "medical_fitness": "Required",
            "qualification": "As per role"
        },
        "Golden Visa": {
            "investment": "Investor / professional criteria",
            "duration": "5–10 years"
        }
    }
}