# Machine Learning Basics

A comprehensive hands-on introduction to fundamental machine learning concepts using Python, Jupyter notebooks, and popular ML frameworks.

## Overview

This repository contains interactive Jupyter notebooks that teach core machine learning concepts through practical examples. Each notebook includes detailed explanations, executable code, and visualizations to help you understand the fundamentals of data science and machine learning.

This is the official exercise repository for the [Create machine learning models](https://docs.microsoft.com/learn/paths/create-machine-learn-models/) learning path on Microsoft Learn.

## What You'll Learn

- **Data Exploration**: Work with NumPy, Pandas, and Matplotlib to explore, analyze, and visualize data
- **Regression**: Build models to predict continuous values
- **Classification**: Create models to categorize data into discrete classes
- **Clustering**: Discover patterns and group similar data points
- **Deep Neural Networks**: Implement neural networks using PyTorch and TensorFlow
- **Convolutional Neural Networks (CNNs)**: Build image classification models
- **Transfer Learning**: Leverage pre-trained models for custom tasks

## Prerequisites

- Basic understanding of Python programming
- Familiarity with mathematical concepts (algebra, statistics)
- A web browser (for running Jupyter notebooks)

## Getting Started

### Option 1: Azure Machine Learning (Recommended)

The easiest way to work with these notebooks is using an Azure Machine Learning compute instance, which provides a pre-configured environment with all necessary dependencies.

### Option 2: Local Setup

To run the notebooks on your own computer, you'll need:

- **Python 3.7+**: We recommend the [Miniconda distribution](https://docs.conda.io/en/latest/miniconda.html)
- **Git**: Install the [Git command line client](https://git-scm.com/downloads)
- **Visual Studio Code**: Download from [code.visualstudio.com](https://code.visualstudio.com/Download)

#### Installation Steps

1. Clone this repository:
   ```bash
   git clone https://github.com/MicrosoftDocs/ml-basics.git
   cd ml-basics
   ```

2. Install required packages:
   ```bash
   pip install jupyter matplotlib pillow requests numpy pandas scikit-learn scikit-image scipy torch torchvision tensorflow
   ```

3. Launch Jupyter:
   ```bash
   jupyter notebook
   ```

For detailed local setup instructions, see [local-setup.md](local-setup.md).

## Repository Structure

```
ml-basics/
├── 01 - Data Exploration.ipynb              # Introduction to data analysis with Python
├── 02 - Regression.ipynb                    # Linear regression techniques
├── 03 - Classification.ipynb                # Classification algorithms
├── 04 - Clustering.ipynb                    # Unsupervised learning and clustering
├── 05a - Deep Neural Networks (PyTorch).ipynb
├── 05a - Deep Neural Networks (TensorFlow).ipynb
├── 05b - Convolutional Neural Networks (PyTorch).ipynb
├── 05b - Convolutional Neural Networks (Tensorflow).ipynb
├── 05c - Transfer Learning (PyTorch).ipynb
├── 05c - Transfer Learning (Tensorflow).ipynb
├── challenges/                              # Practice exercises with solutions
│   ├── 01 - Flights Challenge.ipynb
│   ├── 02 - Real Estate Regression Challenge.ipynb
│   ├── 03 - Wine Classification Challenge.ipynb
│   ├── 04 - Clustering Challenge.ipynb
│   └── 05 - Safari CNN Challenge.ipynb
├── data/                                    # Datasets used in exercises
│   ├── bike-share.csv
│   ├── diabetes.csv
│   ├── grades.csv
│   ├── penguins.csv
│   ├── seeds.csv
│   └── shapes/
└── models/                                  # Pre-trained models directory
```

## Technologies Used

- **Python**: Primary programming language
- **NumPy**: Numerical computing library
- **Pandas**: Data manipulation and analysis
- **Matplotlib**: Data visualization
- **Scikit-Learn**: Machine learning algorithms and tools
- **PyTorch**: Deep learning framework
- **TensorFlow**: Deep learning framework
- **Jupyter**: Interactive computing environment

## How to Use

1. Start with **01 - Data Exploration.ipynb** to understand data manipulation basics
2. Progress through notebooks **02-04** to learn traditional ML algorithms
3. Advance to notebooks **05a-05c** for deep learning topics
4. Test your knowledge with exercises in the `challenges/` folder
5. Each notebook is self-contained but builds on concepts from previous ones
6. Run cells sequentially (top to bottom) for best results

## Challenges

The `challenges/` directory contains practical exercises to reinforce your learning:

- **Flights Challenge**: Analyze flight data from the US Department of Transportation
- **Real Estate Regression**: Predict housing prices
- **Wine Classification**: Classify wine varieties
- **Clustering Challenge**: Apply unsupervised learning techniques
- **Safari CNN Challenge**: Build image classifiers for wildlife photos

Each challenge includes both the problem statement and solution notebooks.

## Contributing

We are not currently accepting external contributions for this repository. If you encounter any problems or have suggestions, please report an issue.

## Code of Conduct

This project has adopted the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/). For more information, see [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Security

For security guidelines, see [SECURITY.md](SECURITY.md).

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

Copyright (c) Microsoft Corporation.

## Additional Resources

- [Microsoft Learn: Introduction to Machine Learning](https://docs.microsoft.com/learn/paths/create-machine-learn-models/)
- [Azure Machine Learning Documentation](https://docs.microsoft.com/azure/machine-learning/)
- [Scikit-Learn Documentation](https://scikit-learn.org/stable/documentation.html)
- [PyTorch Tutorials](https://pytorch.org/tutorials/)
- [TensorFlow Tutorials](https://www.tensorflow.org/tutorials)

## Support

For questions and support:
- Review the [Microsoft Learn documentation](https://docs.microsoft.com/learn/)
- Check existing [GitHub Issues](https://github.com/MicrosoftDocs/ml-basics/issues)
- Report problems through GitHub Issues

---

Happy Learning! Start your machine learning journey today.
