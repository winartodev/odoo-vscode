export const STATE_VERSION = 100

export const stateInit = {
    "OdooEnhance.nextConfigId": 0,
    "OdooEnhance.stateVersion": STATE_VERSION,
}

export function getConfigurationStructure(id: number = 0) {
    return {
        "id": id,
        "name": `New Configuration ${id}`,
        "odooPath": "",
        "addons": [],
        "validatedAddonsPaths": [],
    }
}
