subject_id = "sub-01"
session = 1
reaction_time_s = 0.542
response_correct = True

print("Subject ID:", subject_id)
print("Session:", session)
print("Reaction time (s):", reaction_time_s)
print("Is the response correct?", response_correct)

print("Subject ID type:", type(subject_id))
print("Session type:", type(session))
print("Reaction time type:", type(reaction_time_s))
print("Response correct type:", type(response_correct))

trial_count = 1
print("Trial count before update:", trial_count)

trial_count = trial_count + 1
print("Trial count after update:", trial_count)

print("Reaction time is under 0.600 seconds:", reaction_time_s < 0.600)
print("Reaction time is over 0.600 seconds:", reaction_time_s > 0.600)
print("Session equals 1:", session == 1)
print("Is the response correct?", response_correct == True)

fast_response = reaction_time_s < 0.600
print("Reaction time:", reaction_time_s)
print("Fast response:", fast_response)