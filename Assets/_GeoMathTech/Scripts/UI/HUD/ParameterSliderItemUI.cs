using System;
using GeoMathTech.Core.Curriculum;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace GeoMathTech.UI.HUD
{
    public class ParameterSliderItemUI : MonoBehaviour
    {
        [Header("Referencias UI")]
        [SerializeField] private TMP_Text labelText;
        [SerializeField] private TMP_Text valueText;
        [SerializeField] private Slider slider;

        private SliderParameterConfig _config;
        private Action<string, float> _onValueChangedCallback;

        public string ParameterId => _config.parameterId;
        public float CurrentValue { get; private set; }

        public void Initialize(SliderParameterConfig config, Action<string, float> onValueChanged)
        {
            _config = config;
            _onValueChangedCallback = onValueChanged;

            if (labelText != null)
            {
                labelText.text = config.displayLabel;
            }

            if (slider != null)
            {
                slider.onValueChanged.RemoveAllListeners();
                slider.minValue = config.minValue;
                slider.maxValue = config.maxValue;
                slider.wholeNumbers = false;

                float clampedInitial = Mathf.Clamp(config.initialValue, config.minValue, config.maxValue);
                float quantizedInitial = QuantizeValue(clampedInitial);

                slider.SetValueWithoutNotify(quantizedInitial);
                UpdateValueDisplay(quantizedInitial);

                slider.onValueChanged.AddListener(HandleSliderMoved);
            }
        }

        private void HandleSliderMoved(float rawValue)
        {
            float quantized = QuantizeValue(rawValue);
            if (!Mathf.Approximately(slider.value, quantized))
            {
                slider.SetValueWithoutNotify(quantized);
            }

            UpdateValueDisplay(quantized);
            _onValueChangedCallback?.Invoke(_config.parameterId, quantized);
        }

        private float QuantizeValue(float rawValue)
        {
            if (_config.stepSize <= 0f)
            {
                return (float)Math.Round(rawValue, 2);
            }

            float steps = Mathf.Round((rawValue - _config.minValue) / _config.stepSize);
            float snapped = _config.minValue + (steps * _config.stepSize);
            return Mathf.Clamp((float)Math.Round(snapped, 2), _config.minValue, _config.maxValue);
        }

        private void UpdateValueDisplay(float value)
        {
            CurrentValue = value;
            if (valueText != null)
            {
                string unit = string.IsNullOrWhiteSpace(_config.unitSymbol) ? string.Empty : $" {_config.unitSymbol}";
                valueText.text = $"{value:0.##}{unit}";
            }
        }
    }
}