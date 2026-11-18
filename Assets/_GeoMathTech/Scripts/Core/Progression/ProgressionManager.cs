using System;
using System.Collections.Generic;
using System.IO;
using GeoMathTech.Core.Curriculum;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace GeoMathTech.Core.Progression
{
    public class ProgressionManager : MonoBehaviour
    {
        public static ProgressionManager Instance { get; private set; }

        [Header("Ruta Curricular DBA (6.º y 7.º)")]
        [SerializeField] private List<CurriculumDBA_SO> curriculumUnits = new List<CurriculumDBA_SO>();

        private PlayerProgressData _progressData;
        private string _saveFilePath;

        public IReadOnlyList<CurriculumDBA_SO> CurriculumUnits => curriculumUnits;
        public CurriculumDBA_SO SelectedUnit { get; private set; }
        public LevelChallengeSO SelectedChallenge { get; private set; }
        public PlayerProgressData Progress => _progressData;

        public event Action OnProgressUpdated;

        private void Awake()
        {
            if (Instance != null && Instance != this)
            {
                Destroy(gameObject);
                return;
            }

            Instance = this;
            DontDestroyOnLoad(gameObject);

            _saveFilePath = Path.Combine(Application.persistentDataPath, "geomath_progress.json");
            LoadProgress();
        }

        public void SelectChallengeAndLaunch(CurriculumDBA_SO unit, LevelChallengeSO challenge)
        {
            SelectedUnit = unit;
            SelectedChallenge = challenge;
            SceneManager.LoadScene("02_ChallengeSandbox");
        }

        public void ReturnToLearningPath()
        {
            SceneManager.LoadScene("01_LearningPathMenu");
        }

        public bool IsChallengeCompleted(string challengeId)
        {
            return _progressData.completedChallengeIds.Contains(challengeId);
        }

        public bool IsChallengeUnlocked(int unitIndex, int challengeIndex)
        {
            if (unitIndex == 0 && challengeIndex == 0)
            {
                return true;
            }

            if (challengeIndex > 0)
            {
                LevelChallengeSO previousChallenge = curriculumUnits[unitIndex].challenges[challengeIndex - 1];
                return IsChallengeCompleted(previousChallenge.challengeId);
            }

            CurriculumDBA_SO previousUnit = curriculumUnits[unitIndex - 1];
            if (previousUnit.challenges.Count == 0)
            {
                return true;
            }

            LevelChallengeSO lastChallengeOfPrevUnit = previousUnit.challenges[previousUnit.challenges.Count - 1];
            return IsChallengeCompleted(lastChallengeOfPrevUnit.challengeId);
        }

        public void RegisterChallengeResult(bool isSuccess, int attemptsUsed, float finalValue)
        {
            if (SelectedChallenge == null)
            {
                return;
            }

            string id = SelectedChallenge.challengeId;

            _progressData.attemptLogs.Add(new ChallengeAttemptLog
            {
                challengeId = id,
                timestampIso = DateTime.UtcNow.ToString("o"),
                wasSuccessful = isSuccess,
                attemptsUsed = attemptsUsed,
                finalSubmittedValue = finalValue
            });

            if (isSuccess)
            {
                if (!_progressData.completedChallengeIds.Contains(id))
                {
                    _progressData.completedChallengeIds.Add(id);
                    _progressData.totalXP += SelectedChallenge.xpReward;
                }
            }
            else
            {
                _progressData.currentLives = Mathf.Max(0, _progressData.currentLives - 1);
            }

            SaveProgress();
            OnProgressUpdated?.Invoke();
        }

        public void RefillLives()
        {
            _progressData.currentLives = _progressData.maxLives;
            SaveProgress();
            OnProgressUpdated?.Invoke();
        }

        public void ResetAllProgress()
        {
            _progressData = new PlayerProgressData();
            SaveProgress();
            OnProgressUpdated?.Invoke();
        }

        private void SaveProgress()
        {
            string json = JsonUtility.ToJson(_progressData, true);
            File.WriteAllText(_saveFilePath, json);
        }

        private void LoadProgress()
        {
            if (File.Exists(_saveFilePath))
            {
                string json = File.ReadAllText(_saveFilePath);
                _progressData = JsonUtility.FromJson<PlayerProgressData>(json) ?? new PlayerProgressData();
            }
            else
            {
                _progressData = new PlayerProgressData();
                SaveProgress();
            }
        }
    }
}