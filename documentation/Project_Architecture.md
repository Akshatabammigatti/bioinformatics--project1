flowchart TB

&#x20;   subgraph INPUT\["01 | BIOLOGICAL INPUT DATA"]

&#x20;       A\["Forward Sanger Read<br/>AB1"]

&#x20;       B\["Reverse Sanger Read<br/>AB1"]

&#x20;       C\["WT CD154 Reference<br/>214 aa | Residues 47-260"]

&#x20;       D\["Mutant 1<br/>FASTA Sequence"]

&#x20;       E\["Mutant 2<br/>FASTA Sequence"]

&#x20;   end



&#x20;   subgraph PROCESS\["02 | SEQUENCE PROCESSING"]

&#x20;       F\["Python 3.15 | Biopython"]

&#x20;       G\["Chromatogram Processing<br/>Quality Assessment"]

&#x20;       H\["Sequence Comparison<br/>Reference Alignment"]

&#x20;       A --> F

&#x20;       B --> F

&#x20;       F --> G

&#x20;       C --> H

&#x20;       D --> H

&#x20;       E --> H

&#x20;       G --> H

&#x20;   end



&#x20;   subgraph ANALYSIS\["03 | PROTEIN CHARACTERISATION"]

&#x20;       I\["WT Protein Region<br/>174 aa"]

&#x20;       J\["Mutant 1 Protein Region<br/>174 aa"]

&#x20;       K\["Mutant 2 Protein Region<br/>174 aa"]

&#x20;       L\["Protein Property Analysis<br/>Biopython and ExPASy ProtParam"]

&#x20;       M\["Molecular Weight | pI | GRAVY<br/>Instability Index | Aliphatic Index<br/>Aromaticity"]

&#x20;       H --> I

&#x20;       H --> J

&#x20;       H --> K

&#x20;       I --> L

&#x20;       J --> L

&#x20;       K --> L

&#x20;       L --> M

&#x20;   end



&#x20;   subgraph RESULTS\["04 | COMPARATIVE ANALYSIS"]

&#x20;       N\["WT vs Mutant 1 vs Mutant 2"]

&#x20;       O\["Comparative Results<br/>CSV Reports"]

&#x20;       P\["Visualisation<br/>Chromatograms and Graphs"]

&#x20;       M --> N

&#x20;       N --> O

&#x20;       N --> P

&#x20;   end



&#x20;   subgraph CLOUD\["05 | VERSION CONTROL AND CLOUD"]

&#x20;       Q\["Git"]

&#x20;       R\["GitHub<br/>Code Repository"]

&#x20;       S\["Amazon S3<br/>Private Cloud Storage"]

&#x20;       O --> Q

&#x20;       P --> Q

&#x20;       Q --> R

&#x20;       O --> S

&#x20;       P --> S

&#x20;   end

