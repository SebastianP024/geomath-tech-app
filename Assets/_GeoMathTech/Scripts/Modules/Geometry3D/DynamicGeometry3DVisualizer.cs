using UnityEngine;

namespace GeoMathTech.Modules.Geometry3D
{
    [RequireComponent(typeof(MeshFilter), typeof(MeshRenderer))]
    public class DynamicGeometry3DVisualizer : MonoBehaviour
    {
        [Header("Dimensiones Actuales")]
        [SerializeField] private float baseLength = 4f;
        [SerializeField] private float height = 3f;
        [SerializeField] private float depth = 0.3f;

        [Header("Líneas Guía (Opcional)")]
        [SerializeField] private LineRenderer baseGuideLine;
        [SerializeField] private LineRenderer heightGuideLine;
        [SerializeField] private float guideZOffset = -0.03f;

        private MeshFilter _meshFilter;
        private Mesh _proceduralMesh;

        public float BaseLength => baseLength;
        public float Height => height;
        public float Depth => depth;

        private void Awake()
        {
            _meshFilter = GetComponent<MeshFilter>();
            _proceduralMesh = new Mesh { name = "DynamicTriangularPrismMesh" };
            _meshFilter.sharedMesh = _proceduralMesh;

            RebuildGeometry();
        }

        public void SetDimensions(float newBase, float newHeight, float newDepth = 0.3f)
        {
            baseLength = Mathf.Max(0.2f, newBase);
            height = Mathf.Max(0.2f, newHeight);
            depth = Mathf.Max(0.15f, newDepth);

            RebuildGeometry();
        }

        private void RebuildGeometry()
        {
            if (_proceduralMesh == null)
            {
                return;
            }

            float hb = baseLength * 0.5f;
            float hd = depth * 0.5f;

            // Vértices frontales (-Z) y posteriores (+Z)
            Vector3 f0 = new Vector3(-hb, 0f, -hd);
            Vector3 f1 = new Vector3(hb, 0f, -hd);
            Vector3 f2 = new Vector3(0f, height, -hd);

            Vector3 b0 = new Vector3(-hb, 0f, hd);
            Vector3 b1 = new Vector3(hb, 0f, hd);
            Vector3 b2 = new Vector3(0f, height, hd);

            // 18 vértices separados por cara para mantener bordes nítidos (flat shading)
            Vector3[] vertices = new Vector3[]
            {
                // Cara frontal (0, 1, 2)
                f0, f2, f1,
                // Cara posterior (3, 4, 5)
                b1, b2, b0,
                // Cara inferior / base (6, 7, 8, 9)
                f0, f1, b1, b0,
                // Cara lateral izquierda (10, 11, 12, 13)
                f0, b0, b2, f2,
                // Cara lateral derecha (14, 15, 16, 17)
                f1, f2, b2, b1
            };

            int[] triangles = new int[]
            {
                // Frontal
                0, 1, 2,
                // Posterior
                3, 4, 5,
                // Base
                6, 7, 8,
                6, 8, 9,
                // Lateral izquierda
                10, 11, 12,
                10, 12, 13,
                // Lateral derecha
                14, 15, 16,
                14, 16, 17
            };

            _proceduralMesh.Clear();
            _proceduralMesh.vertices = vertices;
            _proceduralMesh.triangles = triangles;
            _proceduralMesh.RecalculateNormals();
            _proceduralMesh.RecalculateBounds();

            UpdateGuideLines(hb, hd);
        }

        private void UpdateGuideLines(float halfBase, float halfDepth)
        {
            float frontZ = -halfDepth + guideZOffset;

            if (baseGuideLine != null)
            {
                baseGuideLine.positionCount = 2;
                baseGuideLine.useWorldSpace = false;
                baseGuideLine.SetPosition(0, new Vector3(-halfBase, 0f, frontZ));
                baseGuideLine.SetPosition(1, new Vector3(halfBase, 0f, frontZ));
            }

            if (heightGuideLine != null)
            {
                heightGuideLine.positionCount = 2;
                heightGuideLine.useWorldSpace = false;
                heightGuideLine.SetPosition(0, new Vector3(0f, 0f, frontZ));
                heightGuideLine.SetPosition(1, new Vector3(0f, height, frontZ));
            }
        }
    }
}