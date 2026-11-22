using UnityEngine;
using UnityEngine.EventSystems;

namespace GeoMathTech.Modules.Geometry3D
{
    public class OrbitViewportHandler : MonoBehaviour, IDragHandler
    {
        [SerializeField] private Transform targetPivot;
        [SerializeField] private float rotationSpeed = 0.35f;
        [SerializeField] private float minVerticalAngle = -35f;
        [SerializeField] private float maxVerticalAngle = 45f;

        private float _yaw;
        private float _pitch = 12f;

        private void Start()
        {
            if (targetPivot != null)
            {
                Vector3 angles = targetPivot.localEulerAngles;
                _yaw = angles.y;
                ApplyRotation();
            }
        }

        public void OnDrag(PointerEventData eventData)
        {
            if (targetPivot == null)
            {
                return;
            }

            _yaw -= eventData.delta.x * rotationSpeed;
            _pitch = Mathf.Clamp(_pitch + (eventData.delta.y * rotationSpeed), minVerticalAngle, maxVerticalAngle);

            ApplyRotation();
        }

        public void ResetView()
        {
            _yaw = 0f;
            _pitch = 12f;
            ApplyRotation();
        }

        private void ApplyRotation()
        {
            targetPivot.localRotation = Quaternion.Euler(_pitch, _yaw, 0f);
        }
    }
}