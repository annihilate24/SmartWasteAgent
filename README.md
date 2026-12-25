# Smart Waste Collection Agent

A simple Streamlit dashboard for monitoring dustbin fill levels and identifying bins that require collection.

## Features

- Add or update dustbin records
- Track fill levels from 0% to 100%
- View color-coded status for every dustbin:
  - Sufficient space: below 50%
  - Monitor bin: 50% to 79%
  - Collection required: 80% or higher
- View a dedicated list of bins requiring collection
- Clear all saved records for the current session

## Requirements

- Python 3.9 or newer
- Streamlit

## Installation

1. Clone or download this project.

2. Open a terminal in the project directory.

3. Install Streamlit:

   ```powershell
   pip install streamlit
   ```

## Running the App

```powershell
streamlit run app.py
```

Streamlit will open the app in your default browser. If it does not open automatically, use the local URL shown in the terminal, usually `http://localhost:8501`.

## Usage

1. Enter a unique dustbin name.
2. Set its fill percentage.
3. Select **Check Dustbin** to save or update the record.
4. Review the status and progress bar for each dustbin.
5. Use **Dustbins Requiring Collection** to see bins at 80% or above.
6. Select **Clear All Records** to remove all records.

## Status Thresholds

| Fill level | Status |
| --- | --- |
| 0%–49% | Sufficient space |
| 50%–79% | Monitor bin |
| 80%–100% | Collection required |

## Project Structure

```text
SmartWasteAgent/
├── app.py
└── README.md
```

## Session Behavior

Dustbin records are stored in Streamlit session state. Records remain available while the app session is active, but are not persisted after the app process or session is restarted.
