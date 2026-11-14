using System.Collections.Generic;
using UnityEngine;

namespace GeoMathTech.Core.Curriculum
{
    [CreateAssetMenu(fileName = "DBA_Unidad_01", menuName = "GeoMathTech/Curriculum/Unidad DBA")]
    public class CurriculumDBA_SO : ScriptableObject
    {
        [Header("Alineación Curricular MEN Colombia")]
        public string dbaCode;
        public GradeLevel grade;
        public MathAreaType mathArea;
        public string unitTitle;
        [TextArea(3, 5)]
        public string officialDbaStatement;

        [Header("Identidad Visual en Ruta")]
        public Color nodeThemeColor = new Color(0.18f, 0.52f, 0.96f, 1f);
        public Sprite unitIcon;

        [Header("Secuencia de Micro-Retos (5 a 10 min)")]
        public List<LevelChallengeSO> challenges = new List<LevelChallengeSO>();
    }
}