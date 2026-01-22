Title:

Family Health Extraction Script

Description: This Family Health Extraction Script was built to learn the fundamentals of health informatics by working with real clinical data. Using de-identified clinical notes from MTSamples, I developed a Python tool that automatically extracts and analyzes family history information to identify hereditary disease patterns. This type of automated analysis helps healthcare providers assess patient risk, make informed screening recommendations, and support preventive care decisions based on family medical history. I was motivated to build this project to learn practical ways to visualize and represent healthcare data. It was fascinating to read through the sample clinical notes I collected, and I plan to continue expanding the dataset as I implement additional features. 

What dose it do ? 
This tool:
- Automatically extracts family history information from unstructured clinical notes
- Counts and analyzes mentions of family members and hereditary diseases
- Generates professional visualizations of family history patterns


What Tools Did i Use to Build This Tool ? 
- Python 3.14
- matplotlib - Data visualization and chart generation
- collections.Counter - Counting and analyzing patterns in text
- re (Regular Expressions) - Pattern matching and text extraction
- numpy - Numerical operations for chart positioning
- Data Source: MTSamples Medical Transcription Database

What are the Outputs? 


**Family Member Mentions:**
![Family Member Counts](outputs/family_members.png)
*Chart showing which family members are most commonly documented in family history sections*

**Disease Patterns:**
![Disease Counts](outputs/diseases.png)
*Chart showing the most common hereditary conditions mentioned across clinical notes*

Future Enhancements
If I continue this project, I would:
- Expand to 15-20 clinical notes for more comprehensive analysis
- Build an automated risk assessment system to flag high-risk patients based on family history patterns
- Create interactive and animated visualizations to better explore disease trends
- Add age of diagnosis and vital status extraction
- Develop a web interface for clinical use

Author
Hassan Mohamed
Computer Science, University of Minnesota