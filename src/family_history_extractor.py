import numpy as np
import matplotlib.pyplot as plt
from collections import Counter
import re 

def open_family_history(file):
    #Open the Cinical Notes file and read its contents
    file = open(file, 'r')
    content = file.read()
    file.close()
    # Return the contents of the file
    return content

# extract family history sections from the clinical notes
def extract_family_history(content):
    family_history = []
    lines = content.split('\n')
    # Extract lines that start with "FAMILY HISTORY"
    for line in lines:
        if line.upper().startswith("FAMILY HISTORY"):
            family_history.append(line)
    return family_history


# next we count the family members mentioned in the family history sections
def count_family_members(family_history):
    member_counter = Counter()
    # Define a regex pattern to match family member terms and count them
    for entry in family_history:
        members = re.findall(r'\b(mother|father|sister|brother|aunt|uncle|grandmother|grandfather|cousin)\b', entry, re.IGNORECASE)
        members = [m.lower() for m in members]
        member_counter.update(members)
    return member_counter

# count diseases mentioned in the family history sections
def count_diseases(family_history):
    disease_counter = Counter()
    # Define a regex pattern to match disease terms and count them
    for entry in family_history:
        diseases = re.findall(r'\b(cancer|diabetes|heart disease|hypertension|stroke|asthma|depression)\b', entry, re.IGNORECASE)
        diseases = [d.lower() for d in diseases]
        disease_counter.update(diseases)
    return disease_counter

# use matplotlib to visualize the counts using a bar chart
def visualize_family_members(member_counts):
    labels, values = zip(*member_counts.items())
    plt.barh(labels, values)
    for i, v in enumerate(values):
        plt.text(v, i, f' {v}', va='center')
    plt.title('Family Member Counts in Family History')
    plt.xlabel('counts')
    plt.ylabel('family members')
    plt.figsize=(12, 8)
    plt.savefig('outputs/family_members.png',dpi=300, bbox_inches='tight')
    

# use matplotlib to visualize disease counts using a bar chart
def visualize_diseases(disease_counts):
    labels, values = zip(*disease_counts.items())
    plt.figure() 
    labels, values = zip(*disease_counts.items())
    plt.barh(labels, values, color='orange')
    for i, v in enumerate(values):
        plt.text(v, i, f' {v}', va='center')
    plt.title('Disease Counts in Family History')
    plt.xlabel('Counts')
    plt.ylabel('Diseases')
    plt.figsize=(12, 8)
    plt.savefig('outputs/diseases.png', dpi=300, bbox_inches='tight')
    plt.close() 



#Main function to run the extraction, counting, and visualization
def main():
    file = open_family_history("data/clinical_notes.txt")
    fh_sections = extract_family_history(file)
    family_counts = count_family_members(fh_sections)
    disease_counts = count_diseases(fh_sections)
    print(family_counts)
    print(disease_counts)
    visualize_family_members(family_counts)
    visualize_diseases(disease_counts)

    print ("Visualizations saved as 'family_members.png' and 'diseases.png'.")

if __name__ == "__main__":
    main()
