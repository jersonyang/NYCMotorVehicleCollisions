<!-- Project title -->
**NYC Motor Vehicle Collisions**

<!-- Project description, including project overview and functionalities -->
**Project Description**  
An object-oriented Python data analysis pipeline built for **CPE 551** that ingests, cleans, and analyzes **149,575 NYC Open Data Motor Vehicle Collision records** across all five boroughs (Brooklyn, Queens, Manhattan, Bronx, and Staten Island). The project evaluates borough-level collision volume and casualty severity (injuries and fatalities), identifies peak collision hours across the 24-hour cycle, ranks high-risk roadways and corridors, and clusters spatial crash hotspots using rounded GPS coordinates.

**Source Data**
The following link is where we sourced our code. First, we queried it per borough and within the timeline of January 1, 2025 to Nov 14th (date we started).
[NYC Collision Data Reports](https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Crashes/h9gi-nx95/about_data)

**Kernel Info**
The kernel information is pasted out in the first cell in the main.ipynb file. Output is slightly different per device.
Ex, Jerson Yang's output:
Python Version: 3.14.7 (tags/v3.14.7:823f032, Aug  5 2026, 10:51:32) [MSC v.1944 64 bit (AMD64)]
Kernel Executable Path: c:\Users\Jerson Yang\AppData\Local\Python\pythoncore-3.14-64\python.exe 

<!-- Project file/module structure -->
**Project File Structure**  
```text
NYCMotorVehicleCollisions/
├── data/                    # NYC Open Data borough collision CSV datasets
├── collision_data.py        # Data ingestion, record parsing, and field normalization (CollisionDataLoader)
├── collision_analyzer.py    # Borough, temporal, roadway, and spatial clustering analytics (CollisionAnalyzer)
├── main.ipynb               # Executed Jupyter Notebook with tables, charts, and analytical takeaways
├── main.py                  # Standalone Python script entry point for running the pipeline
├── test_collisions.py       # Pytest unit test suite verifying risk classification and peak hour logic
├── requirements.txt         # Python package dependencies
└── README.md                # Project documentation and contributor summary
```

<!-- Project dependencies/environments/libraries, and how to install them on Windows or Mac. For Jupyter Notebook, specify the kernel information -->
**Getting Started**  
### Prerequisites
* Python 3.10 or higher
* `pip` package manager
* Jupyter Notebook or VS Code with the Jupyter extension

### Installation & Setup
1. Clone the repository:
   ```bash
   git clone [https://github.com/jersonyang/NYCMotorVehicleCollisions.git](https://github.com/jersonyang/NYCMotorVehicleCollisions.git)
   cd NYCMotorVehicleCollisions
   ```
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Open File In Code Editor
For this, we used Visual Studio Code

### Running the Analysis & Tests
* **Run the Jupyter Notebook (recommended):** Open `main.ipynb` and run all cells via the Run All button, or one by one to view formatted tables, visualizations, and written findings. You can also do this in the dedicated terminal using the following scripts:
* **Run via CLI script:**
  ```bash
  python main.py
  ```

* **Run the unit tests in Editor:** Open the `test_collisions.py` and select the run dropdown menu to Run as Python File. Outputs are sent to a pycache folder unique to your device.

* **Run unit tests via script (Recommended):**
  ```bash
  pytest
  ```
  If pytest doesn't work, run this:
  ```bash
  python -m pytest
  ```
  
<!-- How the project requirements (both Parts 1 and 2) and grading rubrics (on page 3) are met -->
**Meeting Project & Grading Requirements**  
PART 1
* **Classes and class relationships:** `CollisionData`, `CollisionDataLoader`, and `CollisionAnalyzer`. Their relationships are demonstrated by `CollisionAnalyzer` storing multiple `CollisionData` objects.
* **At Least two functions:** `is_high_risk()` and `identify_peak_collision_times()` in `collision_analyzer.py`
* **Advanced Libraries** Used Pandas for data ingestion, cleanin, and aggregation. Matplotlib used for visualization in `main.ipynb`
* **Exception Handling and Pytest:** Exception handling for any missing files, parsing errors, or unloaded data. There are five tests in `test_collisions.py`
* **Data I/O:** Reads five borough CSV datasets by using `pandas.read_csv()` and then displaying analytical results.
* **Control Flow:** Uses multiple `for` loops and `if` statements for data validation, aggregation, and risk classification.
* **Mutable and immutable data types:** There are lists and dictionaries that store collision records and statistics. Strings, numbers, and tuples are used to represent collision attributes and their geograpic locations.
* **Operator Overloading:** `CollisionData.__str__()` provides readable collision summaries. `CollisionData.__eq__()` compares the colllision IDs.
* **Documentation:** Uses module headers, class and function docstrings, in-line comments, and markdown cells.
* **Use of __name__:** The `if __name__ == "__main__":` construct prevents any standalone execution code from running when the modules are imported.

PART 2
* **Core data type comprehension:** List comprehensions in `compare_boroughs()` and set comprehensions in `get_fatal_and_frequent_intersections()`
* **Built-in library or module:**  `collections.Counter` calculates hourly collision frequencies, and `pathlib.Path` manages the dataset paths.
* **Special Function:** `filter()` and `lambda ` are used in `filter_by_borough()` to select collisions within a specified borough
* **Set Operations:** `get_fatal_and_frequent_intersections()` uses set intersection (`&`) to identify locations meeting both the frequency and fatality criteria.

<!-- Group member names, emails, and Stevens IDs -->
**Contact**  
* Kayla Holmes, kholmes2@stevens.edu, 20019915
* Robert Galletta, rgallett@stevens.edu, 20024886
* Jerson Yang, jyang77@stevens.edu, 20024183

<!-- Main contributions of each group member -->
**Main Contributions**  
* Kayla Holmes:
  * **Dataset Organization (`data/`):** Uploaded initial NYC collision datasets and structured the `data/` folder layout.
  * **Data Ingestion Pipeline (`collision_data.py`, `data-processing`):** Built the foundational data ingestion module (`CollisionData`) and merged the initial `data-processing` pull request into `main`.
* Robert Galletta:
  * **Collision Analytics Module (`collision_analyzer.py`, `data-analysis`):** Built the core `CollisionAnalyzer` methods for risk classification, high-risk intersection identification, borough filtering, and invalid coordinate exclusion.
  * **Visualization & Script Fixes (`collision_visualization.py`, `main.py`):** Developed visualization methods with high-risk location labeling and fixed `CollisionData` filename references and borough count output formatting in `main.py`.
* Jerson Yang:
  * **Repository Setup & Dataset Standardization (`data/`, `README.md`):** Initialized the repository, structured project documentation, and standardized filenames and directory organization across all five borough CSV datasets.
  * **Data Loader Debugging (`collision_data.py`):** Resolved dictionary `.get()` lookups for `off_street` fields, fixed borough column case sensitivity, and aligned CSV file path references on `data-processing` and `main`.
  * **Analysis Integration & Jupyter Notebook (`collision_analyzer.py`, `main.ipynb`):** Implemented additional collision analysis functions and built the end-to-end executed notebook with summary tables, visualizations, and analytical takeaways.
  * **Unit Testing & Release Sync (`test_collisions.py`, `requirements.txt`, `main`):** Wrote `pytest` unit tests covering risk classification and peak collision hours, updated package dependencies, and synced finalized modules onto `main`.

<!-- Project Video - YouTube Unlisted Link -->
[**Project Video**](https://youtu.be/Gi6fLwlF6Vo)

