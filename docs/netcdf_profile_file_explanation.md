# ARGO netCDF Profile File (`*_prof.nc`) – Detailed Documentation

## 1. Introduction

This document describes the structure, dimensions, and variables present in an
ARGO float profile netCDF (`*_prof.nc`) file. These files contain vertical
oceanographic measurements collected by autonomous ARGO floats at different
times and locations.

The dataset follows:
- Argo NetCDF Format version 3.1
- CF-1.6 conventions
- Feature type: trajectoryProfile

Each file corresponds to a single ARGO float and contains multiple vertical
profiles over time.

---

## 2. Dataset Dimensions

The dataset uses the following dimensions:

### 2.1 N_PROF (Number of Profiles)

Meaning:
- Represents the number of individual measurement cycles (profiles)
- Each profile corresponds to one surfacing of the float
- Each profile has one timestamp and one geographic location

Example:
- N_PROF = 444 means the float recorded 444 profiles

Usage in code:
- Used as the TIME dimension
- Index used to select a specific profile

Code example:
profile_index = 0
temperature_profile = ds["TEMP_ADJUSTED"][profile_index]

---

### 2.2 N_LEVELS (Number of Vertical Levels)

Meaning:
- Represents the number of depth levels in each profile
- Each profile contains measurements at multiple depths

Example:
- N_LEVELS = 72 means 72 depth points per profile

Usage in code:
- Used as the DEPTH dimension
- Enables plotting temperature or salinity versus depth

Code example:
depth = ds["PRES_ADJUSTED"][profile_index]
temperature = ds["TEMP_ADJUSTED"][profile_index]

---

### 2.3 N_PARAM (Number of Parameters)

Meaning:
- Number of scientific parameters measured at each depth
- Typically pressure, temperature, and salinity

Usage:
- Mainly metadata
- Not directly used for plotting

---

### 2.4 N_CALIB (Calibration Dimension)

Meaning:
- Stores calibration-related metadata
- Usually fixed at 1

Usage:
- Used internally for sensor calibration information
- Not required for standard analysis

---

### 2.5 N_HISTORY (History Dimension)

Meaning:
- Stores history of quality control or data changes
- Value 0 means no history records present

Usage:
- Not required for this project
- Safe to ignore

---

## 3. Core Scientific Variables

These variables contain the main oceanographic measurements.

---

### 3.1 PRES / PRES_ADJUSTED

Meaning:
- Pressure values in decibars (dbar)
- Used as a proxy for depth (1 dbar ≈ 1 meter)

Dimensions:
- (N_PROF, N_LEVELS)

Recommended usage:
- PRES_ADJUSTED (quality-controlled)

Code usage:
pressure = ds["PRES_ADJUSTED"][profile_index].values

---

### 3.2 TEMP / TEMP_ADJUSTED

Meaning:
- Sea water temperature in degrees Celsius

Dimensions:
- (N_PROF, N_LEVELS)

Recommended usage:
- TEMP_ADJUSTED

Code usage:
temperature = ds["TEMP_ADJUSTED"][profile_index].values

---

### 3.3 PSAL / PSAL_ADJUSTED

Meaning:
- Practical salinity in PSU (Practical Salinity Units)

Dimensions:
- (N_PROF, N_LEVELS)

Recommended usage:
- PSAL_ADJUSTED

Code usage:
salinity = ds["PSAL_ADJUSTED"][profile_index].values

---

## 4. Time Variables

---

### 4.1 JULD

Meaning:
- Time of profile measurement
- Expressed as number of days since 1950-01-01 (UTC)

Dimensions:
- (N_PROF)

Usage:
- Used for time-series analysis
- Converted to datetime during processing

Code usage:
time = ds["JULD"][profile_index].values

---

### 4.2 JULD_QC

Meaning:
- Quality control flag for time
- Indicates reliability of timestamp

Usage:
- Used to filter invalid time records

---

### 4.3 JULD_LOCATION

Meaning:
- Timestamp when location was recorded
- May differ slightly from JULD

Usage:
- Metadata reference

---

## 5. Location Variables

---

### 5.1 LATITUDE

Meaning:
- Latitude of the float at the time of profile (degrees north)

Dimensions:
- (N_PROF)

Code usage:
latitude = ds["LATITUDE"][profile_index].values

---

### 5.2 LONGITUDE

Meaning:
- Longitude of the float at the time of profile (degrees east)

Dimensions:
- (N_PROF)

Code usage:
longitude = ds["LONGITUDE"][profile_index].values

---

### 5.3 POSITION_QC

Meaning:
- Quality control flag for geographic position

Usage:
- Used to ignore unreliable location points

---

## 6. Float Identification & Metadata Variables

---

### PLATFORM_NUMBER
- Unique identifier of the ARGO float

### PROJECT_NAME
- Project under which the float was deployed

### PI_NAME
- Principal Investigator responsible for the float

### PLATFORM_TYPE
- Type of float hardware (e.g., APEX)

### FLOAT_SERIAL_NO
- Manufacturer serial number

### DATA_MODE
- Indicates data processing stage:
  - R: Real-time
  - D: Delayed-mode
  - A: Adjusted

Usage:
- Metadata display
- Filtering based on data quality

---

## 7. Quality Control (QC) Variables

Each main variable has an associated QC flag:

- PRES_QC
- TEMP_QC
- PSAL_QC
- *_ADJUSTED_QC

QC Flag Meaning:
- 1 = Good data
- 2 = Probably good
- 3 = Probably bad
- 4 = Bad data

Usage:
- Used to filter out unreliable measurements

---

## 8. Calibration Variables

Variables prefixed with SCIENTIFIC_CALIB_* store:
- Calibration equations
- Coefficients
- Comments
- Dates

Usage:
- Advanced sensor analysis
- Not required for this project

---

## 9. History Variables

Variables prefixed with HISTORY_* track:
- Data corrections
- Software changes
- QC updates

In this dataset:
- N_HISTORY = 0
- No history records present

Usage:
- Ignored safely

---

## 10. Summary

The `_prof.nc` file provides:
- Time-resolved vertical ocean profiles
- Temperature, salinity, and depth data
- Geographic position for each profile
- Quality-controlled scientific measurements

This file forms the core data source for:
- Graph generation
- Time-series analysis
- Depth-wise comparisons
- Scientific visualization in the FloatChat project
