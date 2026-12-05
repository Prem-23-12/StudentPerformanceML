# StudentPerformanceML

A beginner-friendly Machine Learning project that predicts student examination marks based on the number of hours they study using Linear Regression.

## Project Overview

StudentPerformanceML demonstrates the complete workflow of building a basic Machine Learning model, starting from dataset preparation to model training, evaluation, visualization, and prediction.

The project implements Linear Regression manually using NumPy and also using Scikit-learn.

## Objectives

- Understand the fundamentals of Linear Regression.
- Implement Linear Regression mathematically using NumPy.
- Train a model using Scikit-learn.
- Split data into training and testing sets.
- Evaluate model performance using MAE, MSE, and R² Score.
- Visualize data and regression predictions using Matplotlib.
- Predict marks for new students.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn

## Project Structure

```text
StudentPerformanceML/
│
├── data/
│   └── student_data.csv
│
├── models/
│
├── manual_model.py
├── sklearn_model.py
├── train_test_model.py
├── visualization.py
├── predict_student.py
│
├── requirements.txt
└── README.md
```

## Dataset

The dataset contains two columns:

- `study_hours`: Number of hours a student studies.
- `marks`: Marks obtained by the student.

## Machine Learning Algorithm

**Linear Regression**

The model learns a relationship between study hours and marks using the equation:

`y = b0 + b1x`

Where:

- `y` = Predicted marks
- `b0` = Intercept
- `b1` = Slope
- `x` = Study hours

## Model Evaluation

The model is evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

## Installation and Execution

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project

```bash
cd StudentPerformanceML
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the project

Manual implementation:

```bash
python manual_model.py
```

Scikit-learn implementation:

```bash
python sklearn_model.py
```

Model training and evaluation:

```bash
python train_test_model.py
```

Visualization:

```bash
python visualization.py
```

New student prediction:

```bash
python predict_student.py
```

## Limitations

- The current dataset contains only eight records.
- Only study hours are considered as an input feature.
- The dataset is artificially simple and follows a perfectly linear pattern.
- Predictions outside the observed study-hour range may be unreliable.

## Future Improvements

- Use a larger and more realistic student dataset.
- Introduce multiple input features.
- Explore other regression algorithms.
- Develop a web interface for predictions.
- Compare different Machine Learning models.

## Learning Outcomes

This project helped demonstrate the fundamental Machine Learning workflow, including data preparation, model training, testing, evaluation, visualization, and prediction.

---

**Project:** StudentPerformanceML  
**Algorithm:** Linear Regression  
**Language:** Python