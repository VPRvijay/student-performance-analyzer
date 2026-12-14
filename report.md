# Student Performance Analyzer — One-Page Report

**Scope.** 510 input records were reduced to 500 unique student rows. Blank cells were imputed (numeric median, categorical mode); gender text was normalized; exam dates were parsed from day-month-year. Literal `None` in extracurricular activity was retained as a valid “no activity” value. Negative study hours were floored at zero, and study hours plus Statistics marks were capped at Tukey IQR limits to retain students while limiting extreme values.

## Five findings

1. **Study time has the strongest observed relationship with achievement.** Study hours and average marks correlate at **r = 0.775**; this is an association and does not establish causation.
2. **Attendance also tracks achievement.** Attendance and average marks correlate at **r = 0.425**, a moderate positive relationship.
3. **Mechanical is the highest-scoring department** at **61.78/100**, closely followed by ECE (**61.65**); Commerce averages **59.19**. Differences are small and should be interpreted with group sizes in mind.
4. **Statistics is the weakest subject** (mean **55.54**), while English is strongest (**64.24**), a gap of **8.70 points**.
5. **49 students (9.8%) are at risk** under the brief’s rule (average below 40 or attendance below 65%). Students with reported internet access average **60.83**, compared with **57.23** without; this descriptive gap may reflect other factors and is not a causal estimate.

**Cohort context.** Overall mean average: **60.19**; median: **59.80**. Grade counts: F 8, D 69, C 174, B 166, A 77, A+ 6.

**Suggested action.** Prioritize Statistics support and follow-up for the 49 at-risk students; examine study routines and attendance alongside individual circumstances before selecting interventions.
