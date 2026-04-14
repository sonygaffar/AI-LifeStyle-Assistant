def get_recommendation(disease):

    data = {
        "Heart Disease": {
            "diet": "Oats, fruits, vegetables, fish. Avoid salt, fried food.",
            "precaution": "Avoid smoking and stress.",
            "exercise": "30 min walking daily morning.",
        },

        "Diabetes": {
            "diet": "Brown rice, bitter gourd, eggs. Avoid sugar.",
            "precaution": "Monitor glucose daily.",
            "exercise": "45 min walk after dinner.",
        },

        "Liver Disease": {
            "diet": "Vegetables, fruits. Avoid alcohol and oil.",
            "precaution": "No alcohol consumption.",
            "exercise": "Light yoga 20 min daily.",
        },

        "Kidney Disease": {
            "diet": "Low salt diet, fruits. Avoid protein excess.",
            "precaution": "Control salt intake.",
            "exercise": "Light walking.",
        },

        "Stroke": {
            "diet": "Fruits, vegetables. Avoid oil and junk food.",
            "precaution": "Control BP strictly.",
            "exercise": "Physiotherapy + walking.",
        }
    }

    return (
        data[disease]["diet"],
        data[disease]["precaution"],
        data[disease]["exercise"]
    )