using System;
using System.Collections.Generic;

namespace GeoMathTech.Core.Progression
{
    [Serializable]
    public class ChallengeAttemptLog
    {
        public string challengeId;
        public string timestampIso;
        public bool wasSuccessful;
        public int attemptsUsed;
        public float finalSubmittedValue;
    }

    [Serializable]
    public class PlayerProgressData
    {
        public int totalXP = 0;
        public int currentLives = 5;
        public int maxLives = 5;
        public int currentStreakDays = 1;
        public List<string> completedChallengeIds = new List<string>();
        public List<ChallengeAttemptLog> attemptLogs = new List<ChallengeAttemptLog>();
    }
}