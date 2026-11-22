using System.Collections.Generic;
using GeoMathTech.Core.Curriculum;
using GeoMathTech.Core.MathEngine;
using GeoMathTech.Core.Progression;
using GeoMathTech.UI.HUD;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace GeoMathTech.Modules.Geometry3D
{
    public class GeometryChallengeController : MonoBehaviour
    {
        [Header("Entorno 3D")]
        [SerializeField] private DynamicGeometry3DVisualizer geometryVisualizer;

        [Header("Controles Dinámicos (Sliders)")]
        [SerializeField] private Transform slidersContainer;
        [SerializeField] private ParameterSliderItemUI sliderItemPrefab;

        [Header("HUD Superior e Información Pedagógica")]
        [SerializeField] private TMP_Text challengeTitleText;
        [SerializeField] private TMP_Text pedagogicalGoalText;
        [SerializeField] private TMP_Text liveFormulaText;
        [SerializeField] private TMP_Text targetMetricText;
        [SerializeField] private TMP_Text attemptsText;

        [Header("Retroalimentación y Acciones")]
        [SerializeField] private Button verifyButton;
        [SerializeField] private Button backToMenuButton;
        [SerializeField] private GameObject feedbackPanel;
        [SerializeField] private TMP_Text feedbackTitleText;
        [SerializeField] private TMP_Text feedbackBodyText;
        [SerializeField] private Button continueButton;

        [Header("Reto de Prueba Directa (Si se inicia desde esta escena)")]
        [SerializeField] private LevelChallengeSO fallbackChallenge;

        private LevelChallengeSO _activeChallenge;
        private readonly Dictionary<string, float> _parameterValues = new Dictionary<string, float>();
        private readonly List<ParameterSliderItemUI> _spawnedSliders = new List<ParameterSliderItemUI>();

        private int _remainingAttempts;
        private float _currentCalculatedMetric;
        private bool _isChallengeSolved;

        private void Start()
        {
            _activeChallenge = ProgressionManager.Instance != null && ProgressionManager.Instance.SelectedChallenge != null
                ? ProgressionManager.Instance.SelectedChallenge
                : fallbackChallenge;

            if (_activeChallenge == null)
            {
                Debug.LogError("[GeometryChallengeController] No hay un LevelChallengeSO asignado.");
                return;
            }

            SetupChallengeUI();
            BindButtons();
            RecalculateAndRefreshVisuals();
        }

        private void SetupChallengeUI()
        {
            _remainingAttempts = Mathf.Max(1, _activeChallenge.maxAttempts);
            _isChallengeSolved = false;

            if (feedbackPanel != null)
            {
                feedbackPanel.SetActive(false);
            }

            if (challengeTitleText != null)
            {
                challengeTitleText.text = _activeChallenge.challengeTitle;
            }

            if (pedagogicalGoalText != null)
            {
                pedagogicalGoalText.text = _activeChallenge.pedagogicalGoal;
            }

            if (targetMetricText != null)
            {
                targetMetricText.text = $"Objetivo: {_activeChallenge.targetValue:0.##} {_activeChallenge.targetMetricLabel}";
            }

            UpdateAttemptsLabel();
            BuildParameterSliders();
        }

        private void BuildParameterSliders()
        {
            foreach (Transform child in slidersContainer)
            {
                Destroy(child.gameObject);
            }

            _spawnedSliders.Clear();
            _parameterValues.Clear();

            foreach (SliderParameterConfig param in _activeChallenge.parameters)
            {
                _parameterValues[param.parameterId] = param.initialValue;

                ParameterSliderItemUI item = Instantiate(sliderItemPrefab, slidersContainer);
                item.Initialize(param, OnSliderParameterChanged);
                _spawnedSliders.Add(item);
            }
        }

        private void BindButtons()
        {
            if (verifyButton != null)
            {
                verifyButton.onClick.RemoveAllListeners();
                verifyButton.onClick.AddListener(VerifyCurrentAnswer);
            }

            if (backToMenuButton != null)
            {
                backToMenuButton.onClick.RemoveAllListeners();
                backToMenuButton.onClick.AddListener(ReturnToMenu);
            }

            if (continueButton != null)
            {
                continueButton.onClick.RemoveAllListeners();
                continueButton.onClick.AddListener(HandleContinueClicked);
            }
        }

        private void OnSliderParameterChanged(string parameterId, float newValue)
        {
            _parameterValues[parameterId] = newValue;
            RecalculateAndRefreshVisuals();
        }

        private void RecalculateAndRefreshVisuals()
        {
            float baseVal = GetParam("base", 4f);
            float heightVal = GetParam("height", 3f);
            float depthVal = GetParam("depth", 0.35f);

            if (_activeChallenge.mechanicType == ChallengeMechanicType.VolumenPrismaCilindro)
            {
                geometryVisualizer.SetDimensions(baseVal, heightVal, depthVal);
                _currentCalculatedMetric = GeometryMath.CalculateTriangularPrismVolume(baseVal, heightVal, depthVal);

                if (liveFormulaText != null)
                {
                    liveFormulaText.text =
                        $"V = ((b × h) / 2) × p = (({baseVal:0.##} × {heightVal:0.##}) / 2) × {depthVal:0.##} = <b>{_currentCalculatedMetric:0.##} {_activeChallenge.targetMetricLabel}</b>";
                }
            }
            else
            {
                geometryVisualizer.SetDimensions(baseVal, heightVal, 0.25f);
                _currentCalculatedMetric = GeometryMath.CalculateTriangleArea(baseVal, heightVal);

                if (liveFormulaText != null)
                {
                    liveFormulaText.text =
                        $"A = (b × h) / 2 = ({baseVal:0.##} × {heightVal:0.##}) / 2 = <b>{_currentCalculatedMetric:0.##} {_activeChallenge.targetMetricLabel}</b>";
                }
            }
        }

        private void VerifyCurrentAnswer()
        {
            if (_isChallengeSolved)
            {
                return;
            }

            EvaluationState state = GeometryMath.EvaluateProgress(
                _currentCalculatedMetric,
                _activeChallenge.targetValue,
                _activeChallenge.acceptableTolerance
            );

            int attemptsUsed = (_activeChallenge.maxAttempts - _remainingAttempts) + 1;

            if (state == EvaluationState.TargetReached)
            {
                _isChallengeSolved = true;
                if (ProgressionManager.Instance != null)
                {
                    ProgressionManager.Instance.RegisterChallengeResult(true, attemptsUsed, _currentCalculatedMetric);
                }

                ShowFeedback(
                    $"¡Excelente! +{_activeChallenge.xpReward} XP",
                    _activeChallenge.successExplanation
                );
                return;
            }

            _remainingAttempts = Mathf.Max(0, _remainingAttempts - 1);
            UpdateAttemptsLabel();

            if (_remainingAttempts == 0)
            {
                if (ProgressionManager.Instance != null)
                {
                    ProgressionManager.Instance.RegisterChallengeResult(false, attemptsUsed, _currentCalculatedMetric);
                }

                ShowFeedback(
                    "Sin intentos restantes",
                    $"El valor actual es {_currentCalculatedMetric:0.##} {_activeChallenge.targetMetricLabel} y el objetivo era {_activeChallenge.targetValue:0.##}. ¡Inténtalo de nuevo!"
                );
                return;
            }

            string hint = state == EvaluationState.BelowTarget
                ? _activeChallenge.hintOnLowValue
                : _activeChallenge.hintOnHighValue;

            ShowFeedback("¡Casi lo logras! Revisa la pista", hint);
        }

        private void ShowFeedback(string title, string body)
        {
            if (feedbackPanel == null)
            {
                return;
            }

            feedbackPanel.SetActive(true);
            if (feedbackTitleText != null)
            {
                feedbackTitleText.text = title;
            }

            if (feedbackBodyText != null)
            {
                feedbackBodyText.text = body;
            }
        }

        private void HandleContinueClicked()
        {
            if (_isChallengeSolved || _remainingAttempts == 0)
            {
                ReturnToMenu();
            }
            else if (feedbackPanel != null)
            {
                feedbackPanel.SetActive(false);
            }
        }

        private void ReturnToMenu()
        {
            if (ProgressionManager.Instance != null)
            {
                ProgressionManager.Instance.ReturnToLearningPath();
            }
        }

        private void UpdateAttemptsLabel()
        {
            if (attemptsText != null)
            {
                attemptsText.text = $"Intentos: {_remainingAttempts}/{_activeChallenge.maxAttempts}";
            }
        }

        private float GetParam(string key, float defaultValue)
        {
            return _parameterValues.TryGetValue(key, out float value) ? value : defaultValue;
        }
    }
}