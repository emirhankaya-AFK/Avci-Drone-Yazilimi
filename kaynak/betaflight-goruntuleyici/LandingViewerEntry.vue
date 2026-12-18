<template>
    <section class="mx-4 my-3">
        <UButton
            color="neutral"
            variant="soft"
            :aria-expanded="open"
            aria-controls="landing-model-viewer"
            @click="open = !open"
        >
            {{ $t(open ? "staticModelViewerClose" : "staticModelViewerOpen") }}
        </UButton>
        <div v-if="open" id="landing-model-viewer" class="mt-3">
            <StaticModelViewer />
        </div>
    </section>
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

import { defineAsyncComponent, ref } from "vue";

const StaticModelViewer = defineAsyncComponent(() => import("./StaticModelViewer.vue"));
const open = ref(false);
</script>
