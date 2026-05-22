from flask import Flask, render_template

app = Flask(__name__)

recipes = [

    # AFRICAN MEALS
    {
        "name": "Ugali and Sukuma Wiki",
        "category": "African Traditional",
        "description": "Kenyan maize meal served with healthy collard greens."
    },

    {
        "name": "Jollof Rice",
        "category": "African Traditional",
        "description": "West African tomato rice with vegetables."
    },

    {
        "name": "Pilau",
        "category": "African Traditional",
        "description": "Spiced East African rice dish with herbs."
    },

    {
        "name": "Matoke",
        "category": "African Traditional",
        "description": "Cooked green bananas rich in nutrients."
    },

    {
        "name": "Nyama Choma",
        "category": "African Traditional",
        "description": "Grilled meat served with vegetables."
    },

    {
        "name": "Chapati and Beans",
        "category": "African Traditional",
        "description": "Soft chapati with protein-rich beans."
    },

    {
        "name": "Fish and Ugali",
        "category": "African Traditional",
        "description": "Fresh fish served with ugali and greens."
    },

    {
        "name": "Mukimo",
        "category": "African Traditional",
        "description": "Mashed potatoes mixed with greens and maize."
    },

    # MODERN HEALTHY MEALS
    {
        "name": "Avocado Salad",
        "category": "Modern Healthy",
        "description": "Fresh avocado with tomatoes and cucumber."
    },

    {
        "name": "Fruit Smoothie",
        "category": "Modern Healthy",
        "description": "Banana, berries and yogurt smoothie."
    },

    {
        "name": "Grilled Chicken Bowl",
        "category": "Modern Healthy",
        "description": "Chicken with rice and vegetables."
    },

    {
        "name": "Oatmeal Breakfast",
        "category": "Modern Healthy",
        "description": "Healthy oats with fruits and honey."
    },

    {
        "name": "Vegetable Pasta",
        "category": "Modern Healthy",
        "description": "Whole wheat pasta with mixed vegetables."
    },

    {
        "name": "Protein Pancakes",
        "category": "Modern Healthy",
        "description": "Healthy pancakes rich in protein."
    },

    {
        "name": "Greek Yogurt Bowl",
        "category": "Modern Healthy",
        "description": "Yogurt topped with fruits and nuts."
    },

    {
        "name": "Healthy Burger",
        "category": "Modern Healthy",
        "description": "Low-fat burger with fresh vegetables."
    }
]

diet_plans = [

    "Weight Loss Plan",
    "Muscle Gain Plan",
    "Diabetic Friendly Plan",
    "Low Carb Plan",
    "High Protein Plan",
    "Vegetarian Plan",
    "African Healthy Diet",
    "Fitness Meal Plan"

]

@app.route("/")
def home():
    return render_template(
        "index.html",
        recipes=recipes,
        diet_plans=diet_plans
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)