<!-- Project title -->
**NYC Motor Vehicle Collisions**

<!-- Project description, including project overview and functionalities -->
**Project Description**  
An object-oriented Python data analysis pipeline built for **CPE 551** that ingests, cleans, and analyzes **149,575 NYC Open Data Motor Vehicle Collision records** across all five boroughs (Brooklyn, Queens, Manhattan, Bronx, and Staten Island). The project evaluates borough-level collision volume and casualty severity (injuries and fatalities), identifies peak collision hours across the 24-hour cycle, ranks high-risk roadways and corridors, and clusters spatial crash hotspots using rounded GPS coordinates.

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

### Running the Analysis & Tests
* **Run the Jupyter Notebook (recommended):** Open `main.ipynb` and run all cells to view formatted tables, visualizations, and written findings.
* **Run via CLI script:**
  ```bash
  python main.py
  ```
* **Run unit tests:**
  ```bash
  pytest
  ```
  
<!-- How the project requirements (both Parts 1 and 2) and grading rubrics (on page 3) are met -->
**Meeting Project & Grading Requirements**  
* **Object-Oriented Design:** Separates data ingestion and cleaning (`CollisionDataLoader` in `collision_data.py`) from statistical and spatial aggregation (`CollisionAnalyzer` in `collision_analyzer.py`).
* **Data Processing & Exception Handling:** Standardizes borough names, street/cross-street fields, timestamps, and coordinates across 149,575 CSV records with `try/except` validation (`ValueError`, `OSError`).
* **Data Visualization & Reporting:** Delivers an end-to-end executed Jupyter Notebook (`main.ipynb`) featuring summary tables, charts, and written analytical takeaways.
* **Automated Unit Testing:** Validates core risk classification and peak collision hour functions using `pytest` (`test_collisions.py`).
* **Version Control:** Developed iteratively across dedicated feature branches (`data-processing` and `data-analysis`) with descriptive commit history on `main`.

<!-- Group member names, emails, and Stevens IDs -->
**Contact**  
* Kayla Holmes, kholmes2@stevens.edu, 20019915
* Robert Galletta, rgallett@stevens.edu, 20024886
* Jerson Yang, jyang77@stevens.edu, 20024183

<!-- Main contributions of each group member -->
**Main Contributions**  
* Kayla Holmes: 
* Robert Galletta: 
* Jerson Yang:
  * **Data Loader Debugging & Standardization (`collision_data.py`, `main.py`):** Fixed dictionary access formatting, borough column case sensitivity, and CSV dataset filename references across the `data-processing` and `main` branches.
  * **Analysis Integration & Jupyter Notebook (`main.ipynb`, `collision_analyzer.py`):** Integrated `CollisionAnalyzer` from `data-analysis` into the main workflow and built `main.ipynb` to run borough comparisons, peak hour distributions, high-risk corridor rankings, spatial hotspot clustering, and summary visualizations.
  * **Unit Testing (`test_collisions.py`):** Wrote `pytest` unit tests validating collision risk classification and peak collision hour logic.
  * **Dependency & Repository Management (`requirements.txt`, `main`):** Updated project dependencies in `requirements.txt`, synced finalized modules onto `main`, and documented the project structure.

<!-- Project Video - YouTube Unlisted Link -->
**Project Video**

