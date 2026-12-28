Question 1
What happens if bookings.json does not exist?

The vocabulary bookings is initialized as empty vocabulary []

Question 2
What happens if bookings.json contains invalid JSON?

The error is logged and an empty exception is raised, that is it is passed to the higher program level where the current running code chunk was called. Identified risk is HIGH - saving unavailability, lost the current booking

Question 3
Can existing bookings be lost during a failed write operation? Explain your reasoning.

It can be lost because the "w" option erase file content before writing supplemented bookings vocabulary and the following booking vocabulary will be empty when addition order is trying to be written in booking vocabulary and then to the json-file. Identified risk is HIGH - lost bookings

Question 4
Does the storage module handle file-related exceptions?

Yes, it includes "file not found"-error, "file content is not JSON"-error and OS-level file errors, such as file is defended against writing. Another file-related exceptions are not specified, for instance, file cannot be open, and there is no exception raise identifying them. There is no exception describing noncorrect JSON-structure when content is vocabulary {}, not list, identified risk is HIGH - previous bookings eliminating when bookings replacing with empty list []*

Question 5
What is the biggest reliability risk you identified in this module?

No guarantee the file is rewritten with supplement order. Identified risk is HIGH - lost bookings

*