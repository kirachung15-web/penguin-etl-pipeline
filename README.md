
# Penguin ETL Data Pipeline

## 1. Project Overview

This project implements an Extract, Transform, Load (ETL) data pipeline using the Palmer Penguins dataset.

The purpose of the pipeline is to extract sample penguin observations, clean and transform the data, and load the resulting dataset and summary report into a local storage directory.

The pipeline is written in Python using pandas and is packaged with Docker so that another user can reproduce the workflow without needing to configure the same local Python environment.

## 2. Dataset

The project uses the Palmer Penguins dataset, provided as a CSV file in the `data/` directory.

**Input file:** `data/penguins.csv`

The original dataset contains 344 observations and includes information about:

- Penguin species
- Island
- Bill length and depth
- Flipper length
- Body mass
- Sex
- Year of observation

The sample dataset is included in the project, so no external download is required to run the pipeline.

## 3. ETL Pipeline

The pipeline consists of three main stages.

### Extract

The pipeline reads the sample dataset from `data/penguins.csv` using pandas and loads the observations into a DataFrame.

### Transform

The pipeline performs the following data-cleaning and transformation operations:

1. Inspects the dataset and identifies missing values.
2. Removes rows with missing essential measurement values.
3. Handles missing categorical values.
4. Converts body mass measurements from grams to kilograms.
5. Creates a cleaned dataset with consistent columns.
6. Generates summary statistics, including missing-value counts and species distributions.

The original dataset contains 344 observations. After cleaning, 342 observations remain, meaning 2 rows were removed.

### Load

The pipeline saves two output files in the `output/` directory:

- `cleaned_penguins.csv`: The cleaned and transformed dataset.
- `pipeline_summary.json`: A JSON report containing information about the original and cleaned datasets, missing values, columns, and species counts.

The output directory is stored locally and can also be accessed outside the Docker container through a volume mount.

## 4. Project Structure

```text
penguin-etl-pipeline/
│
├── data/
│   └── penguins.csv
│
├── src/
│   └── pipeline.py
│
├── tests/
│   └── test_pipeline.py
├── assets/
│   └── architecture.svg
│
├── output/
│   ├── cleaned_penguins.csv
│   └── pipeline_summary.json
│
├── Dockerfile
├── requirements.txt
├── README.md
└── .dockerignore
```

## 5. Architecture Diagram

The diagram below shows the CSV input, the three ETL stages inside the Docker container, and the host-mounted output directory that preserves the generated files after the container exits.

![Palmer Penguins ETL architecture](assets/architecture.svg)

## 6. Requirements

To run the project, you need:

- Docker Desktop
- Python 3.12 or later (for running the pipeline and tests locally)
- pip

Docker handles the Python environment and project dependencies when running the container.

## 7. Running the Pipeline with Docker

### Step 1: Open the project directory

Open a terminal and navigate to the project folder:

```bash
cd penguin-etl-pipeline
```

### Step 2: Build the Docker image

Build the Docker image using the included Dockerfile:

```bash
docker build -t penguin-etl-pipeline .
```

### Step 3: Create the output directory

```bash
mkdir -p output
```

### Step 4: Run the container

Run the pipeline and mount the local output directory:

```bash
docker run --rm -v "$(pwd)/output:/app/output" penguin-etl-pipeline
```

The container will execute the ETL pipeline and save the generated files to the local `output/` directory.

### Step 5: Verify the output

Check that both output files were created:

```bash
ls -lh output/
```

The expected files are:

- `cleaned_penguins.csv`
- `pipeline_summary.json`

## 8. Running the Pipeline Without Docker

The pipeline can also be run locally using Python.

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the pipeline:

```bash
python src/pipeline.py
```

The generated files will be saved in the `output/` directory.

## 9. Running Automated Tests

The project includes five automated tests using pytest to verify the pipeline outputs and a key transformation.

Install dependencies if they are not already installed:

```bash
python -m pip install -r requirements.txt
```

Run the tests:

```bash
python -m pytest tests/ -v
```

The tests verify:

1. The cleaned dataset is successfully generated.
2. The JSON summary report is successfully generated.
3. The cleaned dataset contains no missing values.
4. The original and cleaned row counts match the expected results.
5. A sample body mass of 4,500 grams is correctly converted to 4.5 kilograms.

Run the test command above to verify all five tests in your environment.

## 10. Expected Results

A successful pipeline execution should:

- Extract 344 observations from the input dataset.
- Remove 2 rows with missing essential measurements.
- Produce a cleaned dataset containing 342 observations.
- Generate a JSON summary report.
- Save both output files in the local `output/` directory.
- Complete execution successfully inside Docker.

## 11. Reproducibility

This project is designed to be reproducible.

The sample dataset, Python source code, dependency list, automated tests, and Docker configuration are included in the project directory.

Another user can build the Docker image and execute the pipeline using the instructions above without requiring the original development environment.

The Docker volume mount ensures that generated output files remain accessible on the host computer after the container finishes running.

## 12. Running Automated Tests Inside Docker

After building the image, run all five automated tests inside Docker:

`docker run --rm --entrypoint python penguin-etl-pipeline -m pytest tests/ -v`

The tests verify extraction, transformation, missing data handling, loading, and complete pipeline execution.

## 13. Data and Code Credits

- Dataset: Palmer Penguins dataset.
- Research citation: Gorman, K. B., Williams, T. D., and Fraser, W. R. (2014). Ecological sexual dimorphism and environmental variability within a community of Antarctic penguins. PLOS ONE, 9(3), e90081.
- Pipeline code and automated tests: Developed for Data Project 1.
- Dependencies: pandas and pytest.


## Extra Credit: Pipeline Run Metrics

The pipeline automatically reports the number of records read,
rejected, and written, along with elapsed execution time.

Example successful Docker execution:

- Records read: 344
- Records rejected: 2
- Records written: 342
- Elapsed time: 0.0134 seconds

Execution time may vary depending on the machine.


## Extra Credit: GitHub Container Registry

The Docker image is publicly available with version tag v1.0.0.
It supports both linux/amd64 and linux/arm64 architectures.

Pull the image:

```bash
docker pull ghcr.io/kirachung15-web/penguin-etl-pipeline:v1.0.0
```

Run the image:

```bash
mkdir -p output
docker run --rm -v "$(pwd)/output:/app/output" ghcr.io/kirachung15-web/penguin-etl-pipeline:v1.0.0
```

No authentication is required. The cleaned CSV and JSON summary
are saved in the output directory.


## Extra Credit: AWS EC2 Execution

The published Docker image v1.0.0 was successfully
downloaded and executed on an AWS EC2 instance
running Amazon Linux 2023.

Results:
- Records read: 344
- Records rejected: 2
- Records written: 342
- Elapsed time: 0.0161 seconds

Both cleaned_penguins.csv and pipeline_summary.json
were successfully generated on the cloud instance.

