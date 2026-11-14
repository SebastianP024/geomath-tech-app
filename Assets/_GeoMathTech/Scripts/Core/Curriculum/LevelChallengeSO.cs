using System;
using System.Collections.Generic;
using UnityEngine;

namespace GeoMathTech.Core.Curriculum
{
    [Serializable]
    public struct SliderParameterConfig
    {
        public string parameterId;
        public string displayLabel;
        public float minValue;
        public float maxValue;
        public float initialValue;
        public float stepSize;
        public string unitSymbol;
    }

    [CreateAssetMenu(fileName = "Challenge_01", menuName = "GeoMathTech/Curriculum/Level Challenge")]
    public class LevelChallengeSO : ScriptableObject
    {
        [Header("Identificación del Reto")]
        public string challengeId;
        public string challengeTitle;
        [TextArea(2, 4)]
        public string pedagogicalGoal;
        public ChallengeMechanicType mechanicType;

        [Header("Configuración de Controles (Sliders)")]
        public List<SliderParameterConfig> parameters = new List<SliderParameterConfig>();

        [Header("Condición de Victoria")]
        public float targetValue;
        public float acceptableTolerance = 0.05f;
        public string targetMetricLabel;

        [Header("Gamificación y Retroalimentación")]
        public int xpReward = 50;
        public int maxAttempts = 3;
        [TextArea(2, 3)]
        public string hintOnLowValue;
        [TextArea(2, 3)]
        public string hintOnHighValue;
        [TextArea(2, 3)]
        public string successExplanation;
    }
}