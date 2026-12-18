/*
 * This file is part of Betaflight.
 *
 * Betaflight is free software. You can redistribute this software
 * and/or modify this software under the terms of the GNU General
 * Public License as published by the Free Software Foundation,
 * either version 3 of the License, or (at your option) any later
 * version.
 *
 * Betaflight is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
 *
 * See the GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public
 * License along with this software.
 *
 * If not, see <http://www.gnu.org/licenses/>.
 */

import { onBeforeUnmount, onMounted, ref, type Ref } from "vue";
import * as THREE from "three";
import { OrbitControls } from "three/examples/jsm/controls/OrbitControls.js";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";

export function useStaticModelViewer(canvas: Ref<HTMLCanvasElement | null>) {
    const status = ref<"loading" | "ready" | "error">("loading");
    let renderer: THREE.WebGLRenderer | undefined;
    let controls: OrbitControls | undefined;
    let observer: ResizeObserver | undefined;
    let scene: THREE.Scene | undefined;
    let disposed = false;

    function resetView() {
        controls?.reset();
    }

    onMounted(() => {
        const element = canvas.value;
        if (!element) return;
        try {
            renderer = new THREE.WebGLRenderer({ canvas: element, antialias: true });
        } catch {
            status.value = "error";
            return;
        }
        renderer.setPixelRatio(Math.min(globalThis.devicePixelRatio || 1, 2));
        const view = new THREE.PerspectiveCamera(75, 1, 0.01, 100);
        const target = new THREE.Vector3(0, 0.32, 0);
        view.position.copy(target).add(new THREE.Vector3(0, 1.3 * Math.tan(Math.PI / 6), 1.3));
        scene = new THREE.Scene();
        const styles = getComputedStyle(document.documentElement);
        scene.background = new THREE.Color(styles.getPropertyValue("--color-avci-viewer-background").trim());
        scene.add(new THREE.HemisphereLight(0xffffff, 0x344251, 2));
        const light = new THREE.DirectionalLight(0xffffff, 2.2);
        light.position.set(3, 6, 4);
        scene.add(light);
        const ground = new THREE.Mesh(
            new THREE.PlaneGeometry(20, 20),
            new THREE.MeshStandardMaterial({ color: styles.getPropertyValue("--color-avci-flight-ground").trim() }),
        );
        ground.rotation.x = -Math.PI / 2;
        scene.add(ground);
        const grid = new THREE.GridHelper(20, 40);
        const gridMaterials = Array.isArray(grid.material) ? grid.material : [grid.material];
        for (const material of gridMaterials) {
            material.transparent = true;
            material.opacity = 0.18;
        }
        grid.position.y = 0.001;
        scene.add(grid);
        controls = new OrbitControls(view, element);
        controls.target.copy(target);
        controls.minDistance = 0.6;
        controls.maxDistance = 8;
        controls.maxPolarAngle = Math.PI / 2 - 0.02;
        controls.enableDamping = false;
        controls.update();
        controls.saveState();
        const render = () => {
            if (renderer && scene) renderer.render(scene, view);
        };
        const resize = () => {
            const width = Math.max(1, element.clientWidth);
            const height = Math.max(1, element.clientHeight);
            renderer?.setSize(width, height, false);
            view.aspect = width / height;
            view.updateProjectionMatrix();
            render();
        };
        controls.addEventListener("change", render);
        observer = new ResizeObserver(resize);
        observer.observe(element);
        resize();
        new GLTFLoader().load(
            "./resources/models/quad_x.gltf",
            (asset) => {
                if (disposed || !scene) {
                    disposeObject(asset.scene);
                    return;
                }
                const model = asset.scene;
                const size = new THREE.Box3().setFromObject(model).getSize(new THREE.Vector3());
                model.scale.setScalar(0.62 / Math.max(size.x, size.y, size.z, 0.001));
                model.rotation.x = -Math.PI / 2;
                const bounds = new THREE.Box3().setFromObject(model);
                const center = bounds.getCenter(new THREE.Vector3());
                model.position.set(-center.x, -bounds.min.y + 0.005, -center.z);
                scene.add(model);
                status.value = "ready";
                render();
            },
            undefined,
            () => { if (!disposed) status.value = "error"; },
        );
    });

    onBeforeUnmount(() => {
        disposed = true;
        observer?.disconnect();
        controls?.dispose();
        if (scene) disposeObject(scene);
        renderer?.dispose();
    });
    return { status, resetView };
}

function disposeObject(root: THREE.Object3D) {
    root.traverse((object) => {
        if (!(object instanceof THREE.Mesh) && !(object instanceof THREE.LineSegments)) return;
        object.geometry.dispose();
        const materials = Array.isArray(object.material) ? object.material : [object.material];
        for (const material of materials) material.dispose();
    });
}
