import { useCallback } from "react";
import { Particles } from "@tsparticles/react";
/*import { loadSlim } from "tsparticles-slim";*/
import { loadFull } from "tsparticles";


function ParticlesBackground() {

  console.log("Rendering ParticlesBackground");

  const particlesInit = useCallback(async engine => {

    console.log("Initializing tsparticles engine", engine);
    /*await loadSlim(engine);*/
    await loadFull(engine);
    console.log("loadFull completed");
  }, []);


  return (
    <Particles
      id="tsparticles"
      options={{
        fullScreen: { enable: false },
        particles: {
          number: { value: 80 },
          color: { value: "#ffffff" },
          size: { value: 2 },
          move: { enable: true, speed: 0.5 },
          links: { enable: true, color: "#ffffff", distance: 150 },
        },
      }}
      style={{
        position: 'fixed', // clave para que se quede de fondo
        top: 0,
        left: 0,
        width: '100vw',
        height: '100vh',
        zIndex: 0,
        pointerEvents: 'none' // para que no bloquee clics en los inputs
      }}
    />
  );

  
  /*return (

    <Particles
      id="tsparticles"
      init={particlesInit}
      options={{
        fullScreen: {
          enable: true,
          zIndex: -1
        },
        background: {
          color: {
            value: "transparent"
          }
        },
        particles: {
          number: {
            value: 70,
            density: {
              enable: true,
              area: 800
            }
          },
          color: {
            value: "#ff5722"
          },
          opacity: {
            value: 0.6,
            random: true,
            anim: {
              enable: true,
              speed: 1,
              opacity_min: 0.3,
              sync: false
            }
          },
          size: {
            value: 4,
            random: {
              enable: true,
              minimumValue: 2
            },
            anim: {
              enable: true,
              speed: 3,
              size_min: 1,
              sync: false
            }
          },
          move: {
            enable: true,
            speed: 0.8,
            direction: "none",
            outModes: {
              default: "out"
            }
          },
          links: {
            enable: false
          }
        },
        interactivity: {
          events: {
            onHover: {
              enable: false
            },
            onClick: {
              enable: false
            }
          }
        },
        detectRetina: true
      }}
    />
  );*/
}


export default ParticlesBackground;


