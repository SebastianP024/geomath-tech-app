using UnityEngine;

namespace GeoMathTech.Core.MathEngine
{
    public enum EvaluationState
    {
        BelowTarget,
        TargetReached,
        AboveTarget
    }

    public static class GeometryMath
    {
        public static float CalculateTriangleArea(float baseLength, float height)
        {
            float safeBase = Mathf.Max(0f, baseLength);
            float safeHeight = Mathf.Max(0f, height);
            return (safeBase * safeHeight) * 0.5f;
        }

        public static float CalculateIsoscelesTrianglePerimeter(float baseLength, float height)
        {
            float safeBase = Mathf.Max(0f, baseLength);
            float safeHeight = Mathf.Max(0f, height);
            float halfBase = safeBase * 0.5f;
            float sideLength = Mathf.Sqrt((halfBase * halfBase) + (safeHeight * safeHeight));
            return safeBase + (2f * sideLength);
        }

        public static float CalculateTriangularPrismVolume(float baseLength, float triangleHeight, float prismDepth)
        {
            float triangleArea = CalculateTriangleArea(baseLength, triangleHeight);
            float safeDepth = Mathf.Max(0f, prismDepth);
            return triangleArea * safeDepth;
        }

        public static float CalculateCylinderVolume(float radius, float height)
        {
            float safeRadius = Mathf.Max(0f, radius);
            float safeHeight = Mathf.Max(0f, height);
            return Mathf.PI * safeRadius * safeRadius * safeHeight;
        }

        public static EvaluationState EvaluateProgress(float currentValue, float targetValue, float tolerance)
        {
            float difference = currentValue - targetValue;
            if (Mathf.Abs(difference) <= Mathf.Abs(tolerance))
            {
                return EvaluationState.TargetReached;
            }

            return difference < 0f ? EvaluationState.BelowTarget : EvaluationState.AboveTarget;
        }

        public static float CalculateProximityPercentage(float currentValue, float targetValue)
        {
            if (Mathf.Approximately(targetValue, 0f))
            {
                return Mathf.Approximately(currentValue, 0f) ? 100f : 0f;
            }

            float errorRatio = Mathf.Abs(currentValue - targetValue) / Mathf.Abs(targetValue);
            return Mathf.Clamp01(1f - errorRatio) * 100f;
        }
    }
}