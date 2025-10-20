bool vote(int voter, int rank, string name)
{
    
        for (int i = 0; i < candidate_count; i++)
        {
                if (strcmp(candidates[i].name, name) == 0)
                {
                    for (voter = 0; voter < voter_count; voter++)
                        {
                            preference[voter][rank]++;
                             return true;
                            }

                        }
                }
                return false;
        }

