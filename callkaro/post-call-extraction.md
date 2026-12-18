# Dashboard extraction instructions

Choose supported types in the dashboard; this is not an import schema. Use unknown for missing data.

- **name**: Explicitly confirmed applicant name; unknown if not confirmed
- **college**: Confirmed or corrected college only
- **graduation_year**: Confirmed four-digit year only
- **city**: Confirmed or corrected current city
- **notice_period**: Preserve exact response, unknown if missing
- **interview_language**: English, Hindi or mixed based on actual call
- **interview_status**: Completed only for normal close with 3–5 primary questions; otherwise actual exit reason
- **primary_questions_asked**: Count primary technical questions only, not probes
- **technical_answers**: Question ID and factual candidate answer summary; distinguish unanswered and unclear
- **followup_answers**: Actual follow-up questions and answers, never expected answer
- **candidate_quotes**: Exact candidate utterances with question ID; no fabricated quotes
- **concepts_demonstrated**: Only concepts supported by candidate answer; no hiring decision
- **topics_requiring_clarification**: Topics with partial or ambiguous evidence
- **missing_information**: List unconfirmed metadata fields
- **callback_request**: Whether explicitly requested; unknown if not established
- **preferred_callback_time**: Exact requested date/time/timezone; do not claim scheduled
- **candidate_interest_status**: Explicit interest or decline only
- **hr_summary**: Concise factual summary with completion status and uncertainties
- **data_quality_concerns**: Unclear audio, conflicting fields or missing evidence