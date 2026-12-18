<template>
    <UiBox :title="$t('staticModelViewerTitle')" type="neutral">
        <div class="static-model-viewer">
            <p class="text-sm text-dimmed">{{ $t("staticModelViewerHelp") }}</p>
            <div class="static-model-viewer__stage">
                <canvas ref="canvas" :aria-label="$t('staticModelViewerTitle')"></canvas>
                <span v-if="status !== 'ready'" class="static-model-viewer__status">
                    {{ $t(status === "error" ? "staticModelViewerError" : "staticModelViewerLoading") }}
                </span>
            </div>
            <UButton color="neutral" variant="soft" @click="resetView">{{ $t("staticModelViewerReset") }}</UButton>
        </div>
    </UiBox>
</template>

<script setup lang="ts">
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
import { ref } from "vue";
import UiBox from "../elements/UiBox.vue";
import { useStaticModelViewer } from "../../composables/setup/useStaticModelViewer";

const canvas = ref<HTMLCanvasElement | null>(null);
const { status, resetView } = useStaticModelViewer(canvas);
</script>
