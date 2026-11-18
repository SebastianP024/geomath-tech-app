using UnityEngine;
using UnityEngine.SceneManagement;

namespace GeoMathTech.Core.Boot
{
    public class BootstrapLoader : MonoBehaviour
    {
        [SerializeField] private string firstSceneName = "01_LearningPathMenu";

        private void Start()
        {
            SceneManager.LoadScene(firstSceneName);
        }
    }
}