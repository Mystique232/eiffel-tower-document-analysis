Eiffel Tower Document Analysis

Project Overview

This project demonstrates how to process an unstructured document by splitting its content into smaller chunks, extracting important facts, and generating a short summary.

Splitting Strategy

The project uses fixed-size text splitting with a chunk size of 180 characters and an overlap of 30 characters.

This method divides the document into manageable sections while maintaining some context between consecutive chunks.

Key Facts Extracted

* Monument: Eiffel Tower
* Location: Paris, France
* Construction period: 1887–1889
* Event: 1889 World’s Fair
* Designer: Gustave Eiffel’s engineering company
* Annual visitors: Over 7 million
* Lighting upgrade: 2015

Summary

The Eiffel Tower in Paris was constructed between 1887 and 1889 for the 1889 World’s Fair. Despite initial criticism, it became one of the world’s most visited monuments. Special lighting systems were added in 2015 to improve its nighttime appearance and energy efficiency.

Technologies Used

* Python
* JSON
* pathlib

How to Run

Run the following command:

python3 main.py

The program generates structured analysis in JSON format and saves a separate summary text file.